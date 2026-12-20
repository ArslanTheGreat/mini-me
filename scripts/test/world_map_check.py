#!/usr/bin/env python3
"""Check docs/WORLD-MAP.md against the real map code and data tables.

Usage:
    python3 scripts/test/world_map_check.py
    python3 scripts/test/world_map_check.py --page /tmp/WORLD-MAP-broken.md

Exit 0 and print WORLD MAP CHECK OK when the page matches. Exit 1 and print
WORLD MAP CHECK FAILED with each mismatch otherwise. TEST ONLY docs check.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / "projects" / "hidden-gems"
DEFAULT_PAGE = ROOT / "docs" / "WORLD-MAP.md"
LUAU = ROOT / ".tools" / "luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def num(value) -> float:
    return round(float(value), 3)


def tuple_of(cell: str):
    m = re.search(r"\(([-0-9.]+),\s*([-0-9.]+),\s*([-0-9.]+)\)", cell)
    if not m:
        return None
    return tuple(num(x) for x in m.groups())


def fmt(value) -> str:
    return f"{float(value):.3f}".rstrip("0").rstrip(".")


def coord(values) -> str:
    return "(" + ", ".join(fmt(v) for v in values) + ")"


def section_rows(text: str, heading: str):
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if line.strip() == "### " + heading:
            start = i + 1
            break
    if start is None:
        return []
    rows = []
    header_seen = False
    for line in lines[start:]:
        if line.startswith("#"):
            break
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if all(set(c) <= set("-: ") for c in cells):
            continue
        if not header_seen:
            header_seen = True
            continue
        rows.append(cells)
    return rows


def parse_sources():
    errors = []
    config = read(PROJECT / "Shared" / "Config.luau")
    places = {k: int(v) for k, v in re.findall(r"(\w+) = (\d+),", config[config.index("Config.Warp"):config.index("CooldownSeconds")])}
    m = re.search(r"CooldownSeconds = (\d+)", config)
    cooldown_cfg = int(m.group(1)) if m else None

    td = read(PROJECT / "Server" / "TravelDoors.luau")
    by_start = td.index("byPlace = {")
    by_end = td.index("\n\t},\n\n\twidth", by_start)
    by_text = td[by_start:by_end]
    blocks = {}
    marks = [mm for mm in re.finditer(r"\[Places\.(\w+)\] = \{", by_text)]
    for idx, mm in enumerate(marks):
        name = mm.group(1)
        end = marks[idx + 1].start() if idx + 1 < len(marks) else len(by_text)
        block = by_text[mm.start():end]
        doors = []
        for dm in re.finditer(r'key = "(\w+)", name = "([^"]+)", here = Vector3\.new\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\)', block):
            doors.append((dm.group(1), dm.group(2), (num(dm.group(3)), num(dm.group(4)), num(dm.group(5)))))
        arr = re.search(r"arrival = Vector3\.new\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\)", block)
        look = re.search(r"lookAt = Vector3\.new\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\)", block)
        yaw = re.search(r"yaw = ([-0-9.]+)", block)
        blocks[name] = {
            "doors": doors,
            "arrival": tuple(num(arr.group(i)) for i in (1, 2, 3)) if arr else None,
            "lookAt": tuple(num(look.group(i)) for i in (1, 2, 3)) if look else None,
            "yaw": num(yaw.group(1)) if yaw else None,
        }
    cooldown_td = re.search(r"cooldown = cooldownSeconds\(Warp\.CooldownSeconds\)", td)
    timings = {}
    for key in ("arrivalHold", "attempts", "retryDelay", "floodDelay", "settleDelay"):
        mm = re.search(rf"\b{key} = ([\d.]+)", td)
        timings[key] = num(mm.group(1)) if mm else None
    dist = re.search(r"distance = ([\d.]+)", td)
    timings["distance"] = num(dist.group(1)) if dist else None

    sg = read(PROJECT / "Server" / "ServerGuard.luau")
    mm = re.search(r"VILLAGE_SPAWN = Vector3\.new\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\)", sg)
    village_spawn = tuple(num(mm.group(i)) for i in (1, 2, 3)) if mm else None

    fallback = None
    try:
        proj = json.loads(read(PROJECT / "default.project.json"))
        cframe = proj["tree"]["Workspace"]["FallbackSpawn"]["$properties"]["CFrame"]
        fallback = (num(cframe[0]), num(cframe[1]), num(cframe[2]))
    except Exception as exc:
        errors.append(f"cannot read default.project.json FallbackSpawn: {exc}")

    annex = {}
    for label, rel in (("HollowLanterns", "src/server/HollowLanterns.luau"), ("LostMeridian", "src/server/LostMeridian.luau")):
        src = read(PROJECT / rel)
        mm = re.search(r"local BASE = Vector3\.new\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\)", src)
        if not mm:
            errors.append(f"cannot read BASE in {rel}")
            continue
        base = tuple(num(mm.group(i)) for i in (1, 2, 3))
        def p_at(m):
            return tuple(num(base[i] + float(m.group(i + 1))) for i in range(3))
        def named(field):
            m = re.search(rf"{field} = p\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\)", src)
            return p_at(m) if m else None
        veins = []
        vm = re.search(r"veins = \{(.*?)\n\t\t\},", src, re.S)
        if vm:
            for m in re.finditer(r"p\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\)", vm.group(1)):
                veins.append(tuple(num(base[i] + float(m.group(i + 1))) for i in range(3)))
        gates = []
        gm = re.search(r"gates = \{(.*?)\n\t\t\},", src, re.S)
        if gm:
            for m in re.finditer(r'to = "(\w+)", at = p\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\)', gm.group(1)):
                gates.append((m.group(1), tuple(num(base[i] + float(m.group(i + 2))) for i in range(3))))
        annex[label] = {"base": base, "spawn": named("spawn"), "upgrade": named("upgrade"), "gates": gates, "veins": veins}

    zs = read(PROJECT / "src/client/ZoneSoundscape.luau")
    layer_ids = dict(re.findall(r'(\w+) = "(\w+)"', zs[zs.index("local layerIds"):zs.index("local speeds")]))
    zone_beds = {}
    zb = zs[zs.index("local ZONE_BEDS"):zs.index("local STREET_VOLUME")]
    for m in re.finditer(r"(\w+) = \{ ([^}]+) \}", zb):
        zone_beds[m.group(1)] = re.findall(r'"(\w+)"', m.group(2))
    consts = {}
    for key in ("STREET_VOLUME", "INDOOR_VOLUME", "FADE_SECONDS", "INDOOR_RADIUS", "CINDER_RADIUS"):
        m = re.search(rf"local {key} = ([\d.]+)", zs)
        consts[key] = num(m.group(1)) if m else None
    m = re.search(r'if abyss == "vent" or abyss == "trench" then ([\d.]+) elseif abyss == "ruins" or abyss == "twilight" then ([\d.]+) else ([\d.]+)', zs)
    abyss_depths = tuple(num(x) for x in m.groups()) if m else None
    m = re.search(r"sonar\.Volume = depth \* ([\d.]+)", zs)
    sonar_factor = num(m.group(1)) if m else None

    dw = read(PROJECT / "src/shared/Deepworks.luau")
    m = re.search(r"local BASE = \{ x = ([-0-9.]+), y = ([-0-9.]+), z = ([-0-9.]+) \}", dw)
    dw_base = tuple(num(x) for x in m.groups()) if m else None
    sm = re.search(r"return \{\s*wind = math\.max\(([\d.]+), ([\d.]+) - level \* ([\d.]+)\),\s*drip = ([\d.]+) \+ level \* ([\d.]+),\s*rumble = ([\d.]+) \+ level \* ([\d.]+),\s*\}", dw)
    if sm:
        vals = [float(x) for x in sm.groups()]
        def cinder_level(level):
            return {
                "wind": max(vals[0], vals[1] - level * vals[2]),
                "drip": vals[3] + level * vals[4],
                "rumble": vals[5] + level * vals[6],
            }
        cinder_vol = [cinder_level(i) for i in range(4)]
    else:
        cinder_vol = None
        errors.append("cannot read Deepworks.soundscape formula")

    al = read(PROJECT / "Server/AreaLight.luau")
    m = re.search(r"local bench = Vector3\.new\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\)", al)
    bench = tuple(num(x) for x in m.groups()) if m else None

    return {
        "errors": errors, "places": places, "cooldown_cfg": cooldown_cfg, "blocks": blocks,
        "cooldown_td": bool(cooldown_td), "timings": timings, "village_spawn": village_spawn,
        "fallback": fallback, "annex": annex, "layer_ids": layer_ids, "zone_beds": zone_beds,
        "consts": consts, "abyss_depths": abyss_depths, "sonar_factor": sonar_factor,
        "dw_base": dw_base, "cinder_vol": cinder_vol, "bench": bench,
    }


def world_plan_places():
    if not LUAU.exists():
        raise RuntimeError(".tools/luau is missing; cannot query WorldPlan")
    code = '''local Plan = require("./src/shared/WorldPlan")
for _, p in ipairs(Plan.places()) do
  print(string.format("%s\\t%s\\t%s\\t%s\\t%.2f\\t%.2f\\t%.2f\\t%.2f", p.id, p.name, p.kind, p.layer, p.x, p.y, p.z, p.radius))
end
'''
    tmp = PROJECT / ".world_map_check_tmp.luau"
    try:
        tmp.write_text(code, encoding="utf-8")
        r = subprocess.run([str(LUAU), tmp.name], cwd=PROJECT, capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError("WorldPlan query failed: " + (r.stderr or r.stdout))
    finally:
        tmp.unlink(missing_ok=True)
    out = []
    for line in r.stdout.strip().splitlines():
        parts = line.split("\t")
        if len(parts) == 8:
            out.append(parts)
    return out


def check_page(page_path: Path):
    failures = []
    def need(condition, message):
        if not condition:
            failures.append(message)

    if not page_path.exists():
        return [f"page missing: {page_path}"]
    text = read(page_path)
    src = parse_sources()
    failures.extend(src["errors"])

    for heading in ("Zones", "Travel doors", "Door pairs", "Spawn points", "WorldPlan places", "Annex and local spots", "Cutting House and cinder border"):
        rows = section_rows(text, heading)
        need(bool(rows), f"missing table rows for section {heading}")
        for cells in rows:
            citation = cells[-1] if cells else ""
            need("projects/hidden-gems/" in citation, f"{heading} row lacks a repo source citation: {cells[:1]}")

    zone_rows = {r[0]: r for r in section_rows(text, "Zones") if len(r) >= 5}
    for name in ("cinder", "abyss", "street", "indoor"):
        need(name in zone_rows, f"zone row missing: {name}")
    if "cinder" in zone_rows and src["cinder_vol"]:
        vol = zone_rows["cinder"][3]
        for bed in ("wind", "drip", "rumble"):
            m = re.search(rf"{bed}\s+([0-9./]+)", vol)
            got = [num(x) for x in m.group(1).split("/")] if m else []
            want = [num(src["cinder_vol"][i][bed]) for i in range(4)]
            need(got == want, f"cinder {bed} volumes {got} != code {want}")
        need("PickaxeSwing" in zone_rows["cinder"][2] and "PickaxeImpact" in zone_rows["cinder"][2] and "VeinBreak" in zone_rows["cinder"][2], "cinder cue names do not match layerIds")
    if "abyss" in zone_rows and src["abyss_depths"] and src["sonar_factor"]:
        vol = zone_rows["abyss"][3]
        depths = src["abyss_depths"]
        expected = [("vent/trench", depths[0]), ("ruins/twilight", depths[1]), ("other", depths[2])]
        for label, depth in expected:
            ocean = num(depth)
            sonar = num(depth * src["sonar_factor"])
            need(f"{label}: ocean {ocean}, sonar {sonar}" in vol, f"abyss {label} volume should be ocean {ocean}, sonar {sonar}")
        need("WaterLap" in zone_rows["abyss"][2] and "ReefPulse" in zone_rows["abyss"][2], "abyss cue names do not match layerIds")
    if "street" in zone_rows:
        need(str(src["consts"]["STREET_VOLUME"]) in zone_rows["street"][3], f"street volume should be {src['consts']['STREET_VOLUME']}")
        need(src["layer_ids"].get("street") in zone_rows["street"][2], "street cue name does not match layerIds")
    if "indoor" in zone_rows:
        need(str(src["consts"]["INDOOR_VOLUME"]) in zone_rows["indoor"][3], f"indoor volume should be {src['consts']['INDOOR_VOLUME']}")
        need(src["layer_ids"].get("indoor") in zone_rows["indoor"][2], "indoor cue name does not match layerIds")
    for key in ("INDOOR_RADIUS", "FADE_SECONDS", "CINDER_RADIUS"):
        needle = f"{key} = {fmt(src['consts'][key])}"
        need(needle in text, f"missing {needle} on page")

    door_rows = section_rows(text, "Travel doors")
    need(len(door_rows) == 6, f"expected 6 travel door rows, got {len(door_rows)}")
    doc_doors = {}
    for r in door_rows:
        if len(r) < 7:
            failures.append(f"short travel door row: {r[:2]}")
            continue
        m = re.match(r"(.+?) \((\d+)\)", r[0])
        if not m:
            failures.append(f"bad place cell in travel door row: {r[0]}")
            continue
        display, pid = m.group(1), m.group(2)
        place = {"Wellmouth": "Wellmouth", "Hollow Lanterns": "HollowLanterns", "Lost Meridian": "LostMeridian"}.get(display, display)
        doc_doors[(place, r[1].upper())] = r
        need(src["places"].get(place) == int(pid), f"{display} place id {pid} != Config {src['places'].get(place)}")
    for place, block in src["blocks"].items():
        for key, name, here in block["doors"]:
            r = doc_doors.get((place, name.upper()))
            need(r is not None, f"missing travel door {place} -> {name}")
            if not r:
                continue
            need(tuple_of(r[2]) == here, f"{place} -> {name} door here {r[2]} != code {here}")
            if block["arrival"] is None:
                need(r[3].startswith("none"), f"{place} -> {name} arrival should be none")
            else:
                need(tuple_of(r[3]) == block["arrival"], f"{place} -> {name} arrival {r[3]} != code {block['arrival']}")
                need(tuple_of(r[4]) == block["lookAt"], f"{place} -> {name} lookAt {r[4]} != code {block['lookAt']}")
            need(num(r[5]) == block["yaw"], f"{place} -> {name} yaw {r[5]} != code {block['yaw']}")

    cfg_cd = src["cooldown_cfg"]
    need(src["cooldown_td"], "TravelDoors Cfg.cooldown no longer reads Warp.CooldownSeconds")
    need(f"CooldownSeconds = {cfg_cd}" in text, f"page missing CooldownSeconds = {cfg_cd}")
    for key, value in src["timings"].items():
        if key == "distance":
            continue
        need(f"{key} = {fmt(value)}" in text, f"page missing {key} = {fmt(value)}")
    pair_rows = {r[0]: r for r in section_rows(text, "Door pairs") if len(r) >= 4}
    for pair in ("Wellmouth <-> Hollow Lanterns", "Wellmouth <-> Lost Meridian", "Hollow Lanterns <-> Lost Meridian"):
        need(pair in pair_rows, f"door pair missing: {pair}")
        if pair in pair_rows:
            cd = re.match(r"(\d+)", pair_rows[pair][2])
            need(cd and int(cd.group(1)) == cfg_cd, f"{pair} cooldown {pair_rows[pair][2]} != {cfg_cd} s")
    def door_here(place, dest_key):
        for key, n, here in src["blocks"][place]["doors"]:
            if key == dest_key:
                return coord(here)
        return None
    for pair, a, b in (
        ("Wellmouth <-> Hollow Lanterns", ("Wellmouth", "HollowLanterns"), ("HollowLanterns", "Wellmouth")),
        ("Wellmouth <-> Lost Meridian", ("Wellmouth", "LostMeridian"), ("LostMeridian", "Wellmouth")),
        ("Hollow Lanterns <-> Lost Meridian", ("HollowLanterns", "LostMeridian"), ("LostMeridian", "HollowLanterns")),
    ):
        if pair in pair_rows:
            ends = pair_rows[pair][1]
            need(door_here(*a) in ends, f"{pair} ends missing {door_here(*a)}")
            need(door_here(*b) in ends, f"{pair} ends missing {door_here(*b)}")

    spawn_rows = {r[0]: r for r in section_rows(text, "Spawn points") if len(r) >= 4}
    expected_spawns = {
        "Wellmouth village spawn": (src["village_spawn"], None, "ServerGuard.luau"),
        "Project fallback spawn": (src["fallback"], None, "default.project.json"),
        "Hollow Lanterns place spawn": (src["annex"].get("HollowLanterns", {}).get("spawn"), None, "HollowLanterns.luau"),
        "Lost Meridian place spawn": (src["annex"].get("LostMeridian", {}).get("spawn"), None, "LostMeridian.luau"),
        "Hollow Lanterns travel arrival": (src["blocks"].get("HollowLanterns", {}).get("arrival"), src["blocks"].get("HollowLanterns", {}).get("lookAt"), "TravelDoors.luau"),
        "Lost Meridian travel arrival": (src["blocks"].get("LostMeridian", {}).get("arrival"), src["blocks"].get("LostMeridian", {}).get("lookAt"), "TravelDoors.luau"),
    }
    for name, (where, look, source_name) in expected_spawns.items():
        need(name in spawn_rows, f"spawn row missing: {name}")
        if name not in spawn_rows:
            continue
        r = spawn_rows[name]
        need(tuple_of(r[1]) == where, f"{name} coordinates {r[1]} != code {where}")
        if look is not None:
            need(tuple_of(r[2]) == look, f"{name} lookAt {r[2]} != code {look}")
        need(source_name in r[3], f"{name} source should name {source_name}")

    wp_rows = {r[0]: r for r in section_rows(text, "WorldPlan places") if len(r) >= 9}
    try:
        actual = world_plan_places()
    except Exception as exc:
        failures.append(str(exc))
        actual = []
    need(len(actual) == 50, f"WorldPlan should return 50 places, got {len(actual)}")
    for parts in actual:
        pid, name, kind, layer, x, y, z, radius = parts
        r = wp_rows.get(pid)
        need(r is not None, f"WorldPlan row missing: {pid}")
        if not r:
            continue
        need(r[1] == name, f"{pid} name {r[1]} != code {name}")
        need(r[2] == kind, f"{pid} kind {r[2]} != code {kind}")
        need(r[3] == layer, f"{pid} layer {r[3]} != code {layer}")
        for idx, want in zip((4, 5, 6, 7), (x, y, z, radius)):
            need(num(r[idx]) == num(want), f"{pid} field {idx} {r[idx]} != code {want}")
    need(len(wp_rows) == 50, f"page should list 50 WorldPlan places, got {len(wp_rows)}")

    annex_rows = {r[0]: r for r in section_rows(text, "Annex and local spots") if len(r) >= 3}
    expected_annex = {}
    for place, label in (("HollowLanterns", "Hollow Lanterns"), ("LostMeridian", "Lost Meridian")):
        a = src["annex"].get(place)
        if not a:
            continue
        expected_annex[f"{label} spawn"] = a["spawn"]
        expected_annex[f"{label} upgrade"] = a["upgrade"]
        for to, at in a["gates"]:
            expected_annex[f"{label} gate to {to}"] = at
        for i, v in enumerate(a["veins"], 1):
            expected_annex[f"{label} vein {i}"] = v
    need(len(expected_annex) == 20, f"expected 20 annex local spots, got {len(expected_annex)}")
    for name, where in expected_annex.items():
        need(name in annex_rows, f"annex spot missing: {name}")
        if name in annex_rows:
            need(tuple_of(annex_rows[name][1]) == where, f"{name} coordinates {annex_rows[name][1]} != code {where}")

    local_rows = {r[0]: r for r in section_rows(text, "Cutting House and cinder border") if len(r) >= 3}
    need("Cutting House bench" in local_rows, "Cutting House bench row missing")
    if "Cutting House bench" in local_rows:
        need(tuple_of(local_rows["Cutting House bench"][1]) == src["bench"], f"bench {local_rows['Cutting House bench'][1]} != AreaLight {src['bench']}")
    need("Deepworks base" in local_rows, "Deepworks base row missing")
    if "Deepworks base" in local_rows:
        need(tuple_of(local_rows["Deepworks base"][1]) == src["dw_base"], f"Deepworks base {local_rows['Deepworks base'][1]} != code {src['dw_base']}")
    need("Cinder/submerged border" in local_rows, "Cinder/submerged border row missing")
    if "Cinder/submerged border" in local_rows and src["dw_base"]:
        border = (num(src["dw_base"][0] + src["consts"]["CINDER_RADIUS"]), src["dw_base"][1], src["dw_base"][2])
        need(tuple_of(local_rows["Cinder/submerged border"][1]) == border, f"cinder border {local_rows['Cinder/submerged border'][1]} != code {border}")

    for needle in ("TEST ONLY", "Does not cover", "mine", "Parked", "not confirmed", "older docs", "50 owned places"):
        need(needle in text, f"page missing required text: {needle}")
    return failures


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check docs/WORLD-MAP.md against the map code.")
    parser.add_argument("--page", default=str(DEFAULT_PAGE), help="page to check (default docs/WORLD-MAP.md)")
    args = parser.parse_args(argv)
    try:
        failures = check_page(Path(args.page))
    except Exception as exc:
        failures = [f"checker error: {exc}"]
    if failures:
        print("WORLD MAP CHECK FAILED")
        for item in failures:
            print(" - " + item)
        return 1
    print("WORLD MAP CHECK OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
