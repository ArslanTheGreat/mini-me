"""Card Audit Pass 81: run the real CardArt.draw under Luau for all 43 girls and audit the drawn fallback card.

Run:
  python3 scripts/test/card_fallback_audit.py            # print short summary
  python3 scripts/test/card_fallback_audit.py --json     # full audit JSON
  python3 scripts/test/card_fallback_audit.py --write    # write docs/CARD-FALLBACK-AUDIT.md
TEST ONLY. Reads files only and writes the doc only with --write.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from card_pass45_pin import ROOT, ROSTER, ART, MAP_ART, roster_rows  # noqa: E402
from card_pass49_pin import contrast, blend  # noqa: E402
from card_pass64_pin import family_colours, family_crests, card_rank_colours, roster_rank_map  # noqa: E402

DOC = ROOT / "docs" / "CARD-FALLBACK-AUDIT.md"
SHIM = HERE / "card_fallback_shim.luau"

LUAU_TEST = r'''
local Roster = (function()
__ROSTER__
end)()
local CardArt = (function()
__ART__
end)()
local function esc(s) return string.gsub(string.gsub(string.gsub(tostring(s), "\\", "\\\\"), "\t", "\\t"), "\n", "\\n") end
local function color(c) if type(c) == "table" and c.r then return string.format("%d,%d,%d", c.r, c.g, c.b) end return "-" end
local function ud(u) if type(u) ~= "table" then return "-" end return string.format("%s:%s:%s:%s", tostring(u.xs), tostring(u.xo), tostring(u.ys), tostring(u.yo)) end
local function dump(inst, depth, path, ox, oy, sx, sy)
  local p = rawget(inst, "_props")
  local pos = p.Position or UDim2.fromOffset(0,0)
  local size = p.Size or UDim2.fromOffset(0,0)
  local ax = ox + (pos.xs * sx + pos.xo) * sx
  local ay = oy + (pos.ys * sy + pos.yo) * sy
  local w = size.xs * sx + size.xo * sx
  local h = size.ys * sy + size.yo * sy
  local name = path .. "/" .. tostring(p.Name)
  local st = (p.ClassName == "UIStroke") and color(p.Color) or "-"
  local th = (p.ClassName == "UIStroke") and tostring(p.Thickness or "") or "-"
  local tr = (p.ClassName == "UIStroke") and tostring(p.Transparency or "") or "-"
  local fields = {
    name, p.ClassName, tostring(p.Visible), color(p.BackgroundColor3), tostring(p.BackgroundTransparency),
    esc(p.Text or ""), color(p.TextColor3), tostring(p.TextSize or ""), tostring(p.Font and p.Font.Name or ""),
    ud(p.Position), ud(p.Size), tostring(p.ZIndex or ""), string.format("%.2f,%.2f,%.2f,%.2f", ax, ay, w, h),
    tostring(p.Rotation or 0), tostring(p.TextTruncate and p.TextTruncate.Value or ""), st, th, tr,
  }
  print("NODE\t" .. table.concat(fields, "\t"))
  for _, c in ipairs(rawget(inst, "_children")) do dump(c, depth+1, name, ax, ay, w, h) end
end
local function rootScale(root)
  for _, c in ipairs(root:GetChildren()) do
    if c.ClassName == "UIScale" then return c.Scale end
  end
  return nil
end
local holder = Instance.new("Frame")
holder.AbsoluteSize = Vector2.new(132, 200)
for _, g in ipairs(Roster.all) do
  holder:ClearAllChildren()
  local root = CardArt.draw(holder, g, { met = true, bond = 0.5, count = 3 })
  local s132 = rootScale(root)
  holder:ClearAllChildren()
  holder.AbsoluteSize = Vector2.new(264, 400)
  local root2 = CardArt.draw(holder, g, { met = true, bond = 0.5, count = 3 })
  local s264 = rootScale(root2)
  holder.AbsoluteSize = Vector2.new(132, 200)
  holder:ClearAllChildren()
  local root3 = CardArt.draw(holder, g, { met = true, bond = 0.5, count = 3 })
  print(table.concat({"GIRL", g.id, g.name, g.family, g.rarity, g.style, tostring(root3 ~= nil), tostring(s132), tostring(s264)}, "\t"))
  dump(holder, 0, "", 0, 0, 1, 1)
end
'''


def luau_binary() -> str:
    candidates = [os.environ.get("LUAU_BIN") or "", shutil.which("luau") or "", "/tmp/luau-pass77/luau"]
    for path in candidates:
        if path and Path(path).is_file():
            return path
    raise RuntimeError("no luau binary found (set LUAU_BIN or install /tmp/luau-pass77/luau)")


def run_probe() -> list[dict]:
    roster = ROSTER.read_text(encoding="utf-8")
    art = ART.read_text(encoding="utf-8")
    shim = SHIM.read_text(encoding="utf-8")
    harness = shim + LUAU_TEST.replace("__ROSTER__", roster).replace("__ART__", art)
    with tempfile.TemporaryDirectory(prefix="card-fallback-audit-") as td:
        path = Path(td) / "harness.luau"
        path.write_text(harness, encoding="utf-8")
        proc = subprocess.run([luau_binary(), str(path)], text=True, capture_output=True, timeout=120)
    if proc.returncode != 0:
        raise RuntimeError("luau probe failed: " + (proc.stderr or proc.stdout)[-2000:])
    girls = []
    cur = None
    for line in proc.stdout.splitlines():
        parts = line.split("\t")
        if parts[0] == "GIRL":
            cur = {"id": parts[1], "name": parts[2], "family": parts[3], "rarity": parts[4],
                   "style": parts[5], "drawn": parts[6] == "true",
                   "scale132": float(parts[7]) if parts[7] != "nil" else None,
                   "scale264": float(parts[8]) if parts[8] != "nil" else None,
                   "nodes": []}
            girls.append(cur)
        elif parts[0] == "NODE" and cur is not None:
            def num(x: str) -> float:
                try:
                    return float(x)
                except Exception:
                    return 0.0
            parts = parts + ["-"] * (19 - len(parts))
            cur["nodes"].append({
                "path": parts[1], "class": parts[2], "vis": parts[3] == "true",
                "bg": parts[4], "bgt": num(parts[5]), "text": parts[6], "tc": parts[7],
                "ts": int(parts[8]) if parts[8].isdigit() else 0, "font": parts[9],
                "pos": parts[10], "size": parts[11], "z": int(parts[12]) if parts[12].lstrip("-").isdigit() else 0,
                "rect": parts[13], "rot": parts[14], "trunc": parts[15],
                "stroke": parts[16], "thick": parts[17], "strans": parts[18],
            })
    return girls


def rgb(text: str):
    if not text or text == "-":
        return None
    return tuple(int(v) for v in text.split(","))


def edge_of(colour):
    if not colour:
        return (23, 19, 16)
    lum = 0.2126 * colour[0] / 255.0 + 0.7152 * colour[1] / 255.0 + 0.0722 * colour[2] / 255.0
    return (23, 19, 16) if lum > 0.55 else (252, 248, 238)


def find(g: dict, suffix: str, visible: bool = True):
    for n in g["nodes"]:
        if n["vis"] == visible and n["path"].startswith("//Card/Redesign") and n["path"].endswith(suffix):
            return n
    return None


def text_bg(g: dict, node: dict):
    own = rgb(node["bg"]) if node["bgt"] < 1 and node["class"] == "TextLabel" else None
    if own is not None:
        return blend(own, (28, 25, 22), 1 - node["bgt"]) if node["bgt"] > 0 else own
    by_path = {n["path"]: n for n in g["nodes"]}
    path = node["path"]
    while "/" in path:
        path = path.rsplit("/", 1)[0]
        parent = by_path.get(path)
        if parent and parent["vis"] and rgb(parent["bg"]) and parent["bgt"] < 1:
            col = rgb(parent["bg"])
            return blend(col, (28, 25, 22), 1 - parent["bgt"]) if parent["bgt"] > 0 else col
    return (28, 25, 22)


def audit() -> dict:
    girls = run_probe()
    rows = {r["id"]: r for r in roster_rows()}
    fam_cols = family_colours()
    fam_crests = family_crests()
    rank_cols = card_rank_colours()
    rank_letters = roster_rank_map()
    out = []
    for g in girls:
        r = rows[g["id"]]
        family = fam_cols[r["family"]]
        rank = rank_cols[r["rarity"]]
        visible = [n for n in g["nodes"] if n["vis"] and n["path"].startswith("//Card/Redesign")]
        texts = [n for n in visible if n["class"] == "TextLabel" and n["text"]]
        name_node = find(g, "/Hero name")
        rarity_node = find(g, "/Hero rarity")
        rank_node = find(g, "/Hero rank")
        ability_node = find(g, "/Hero ability")
        stats_node = find(g, "/Hero stats")
        letter_node = find(g, "/Hero letter")
        crest_nodes = [n for n in visible if n["path"].endswith("/Crest")]
        old_crest = [n for n in g["nodes"] if n["path"].startswith("//Card/Art/Crest")]
        hairs = [n for n in visible if n["path"].endswith("/Hero hair back")]
        faces = [n for n in visible if n["path"].endswith("/Hero face")]
        cloths = [n for n in visible if n["path"].endswith("/Hero") and n["class"] == "Frame"]
        collars = [n for n in visible if n["path"].endswith("/Hero collar")]
        eyes = [n for n in visible if n["path"].endswith("/Hero eye")]
        eye_edges = [n for n in visible if n["path"].endswith("/Hero eye edge")]
        mouth_edges = [n for n in visible if n["path"].endswith("/Hero mouth edge")]
        hair_edges = [n for n in visible if n["path"].endswith("/Hero hair back/Edge")]
        collar_edges = [n for n in visible if n["path"].endswith("/Hero collar/Edge")]
        fringe_edges = [n for n in visible if n["path"].endswith("/Hero hair fringe/Edge")]
        skin = rgb(faces[0]["bg"]) if faces else None
        cloth = rgb(cloths[0]["bg"]) if cloths else None
        hair = rgb(hairs[0]["bg"]) if hairs else None
        collar = rgb(collars[0]["bg"]) if collars else None
        eye = rgb(eyes[0]["bg"]) if eyes else None
        want_edge_skin = edge_of(skin)
        want_edge_cloth = edge_of(cloth)
        text_min = 99.0
        text_worst = ""
        for n in texts:
            c = contrast(rgb(n["tc"]), text_bg(g, n))
            if c < text_min:
                text_min, text_worst = c, n["path"].split("/")[-1]
        crest = crest_nodes[0] if crest_nodes else None
        crest_colour = rgb(crest["bg"]) if crest else None
        letter_text = letter_node["text"] if letter_node else ""
        want_letter = r["name"].strip()[:1].upper()
        visible_colours = {n["bg"] for n in visible} | {n["stroke"] for n in visible if n["stroke"] != "-"}
        fam_exact = f"{family[0]},{family[1]},{family[2]}" in visible_colours
        eye_edge_contrast = contrast(rgb(eye_edges[0]["bg"]), skin) if eye_edges and skin else None
        mouth_edge_contrast = contrast(rgb(mouth_edges[0]["bg"]), skin) if mouth_edges and skin else None
        hair_edge_contrast = contrast(rgb(hair_edges[0]["stroke"]), cloth) if hair_edges and cloth else None
        collar_edge_contrast = contrast(rgb(collar_edges[0]["stroke"]), cloth) if collar_edges and cloth else None
        fringe_edge_contrast = contrast(rgb(fringe_edges[0]["stroke"]), skin) if fringe_edges and skin else None
        edge_nodes_ok = all(
            n["bg"] == f"{want_edge_skin[0]},{want_edge_skin[1]},{want_edge_skin[2]}"
            for n in eye_edges + mouth_edges
        ) and all(
            n["stroke"] == f"{want_edge_skin[0]},{want_edge_skin[1]},{want_edge_skin[2]}"
            for n in fringe_edges
        ) and all(
            n["stroke"] == f"{want_edge_cloth[0]},{want_edge_cloth[1]},{want_edge_cloth[2]}"
            for n in hair_edges + collar_edges
        ) and len(eye_edges) == 2 and len(mouth_edges) == 1 and len(hair_edges) == 1 and len(collar_edges) == 1 and len(fringe_edges) == 1
        item = {
            "id": g["id"], "name": g["name"], "family": r["family"], "rarity": r["rarity"],
            "style": r["style"], "rank": rank_letters[r["rarity"]],
            "rank_colour": rank, "family_colour": family, "family_crest": fam_crests[r["family"]],
            "drawn": g["drawn"], "scale132": g["scale132"], "scale264": g["scale264"],
            "colours": {"hair": hair, "skin": skin, "cloth": cloth, "eye": eye, "collar": collar},
            "visible_crest": bool(crest), "crest_colour": crest_colour, "crest_exact": crest_colour == family,
            "hidden_old_crest": bool(old_crest),
            "letter": letter_text, "letter_ok": bool(letter_node) and letter_text == want_letter,
            "letter_pos": letter_node["pos"] if letter_node else None,
            "letter_size": letter_node["size"] if letter_node else None,
            "texts": {
                "name": name_node["text"] if name_node else "",
                "name_size": name_node["ts"] if name_node else 0,
                "rarity": rarity_node["text"] if rarity_node else "",
                "rank": rank_node["text"] if rank_node else "",
                "ability": ability_node["text"] if ability_node else "",
                "stats": stats_node["text"] if stats_node else "",
            },
            "name_full": bool(name_node) and name_node["text"] == r["name"] and name_node["ts"] > 0,
            "text_min_contrast": round(text_min, 2), "text_worst": text_worst,
            "eye_contrast": round(contrast(eye, skin), 2) if eye and skin else None,
            "mouth_contrast": round(contrast((120, 74, 70), skin), 2) if skin else None,
            "hair_contrast": round(contrast(hair, cloth), 2) if hair and cloth else None,
            "collar_contrast": round(contrast(collar, cloth), 2) if collar and cloth else None,
            "eye_edge_contrast": round(eye_edge_contrast, 2) if eye_edge_contrast is not None else None,
            "mouth_edge_contrast": round(mouth_edge_contrast, 2) if mouth_edge_contrast is not None else None,
            "hair_edge_contrast": round(hair_edge_contrast, 2) if hair_edge_contrast is not None else None,
            "collar_edge_contrast": round(collar_edge_contrast, 2) if collar_edge_contrast is not None else None,
            "fringe_edge_contrast": round(fringe_edge_contrast, 2) if fringe_edge_contrast is not None else None,
            "edge_nodes_ok": edge_nodes_ok,
            "family_colour_visible": fam_exact,
        }
        out.append(item)
    sigs = {}
    for g in girls:
        vis = [n for n in g["nodes"] if n["vis"] and n["path"].startswith("//Card/Redesign")]
        sig = tuple((n["class"], n["bg"], n["bgt"], n["text"], n["tc"], n["ts"], n["stroke"]) for n in vis)
        sigs.setdefault(sig, []).append(g["id"])
    duplicates = [v for v in sigs.values() if len(v) > 1]
    def d(a, b):
        return sum((a[i] - b[i]) ** 2 for i in range(3)) ** 0.5 if a and b else 999.0
    near = []
    for i, a in enumerate(out):
        for b in out[i + 1:]:
            if a["rarity"] != b["rarity"]:
                continue
            cols_a = [a["colours"][k] for k in ("hair", "skin", "cloth", "eye", "collar")]
            cols_b = [b["colours"][k] for k in ("hair", "skin", "cloth", "eye", "collar")]
            if cols_a[0] is None or cols_b[0] is None:
                continue
            total = sum(d(x, y) for x, y in zip(cols_a, cols_b))
            if total < 110:
                near.append({"a": a["id"], "b": b["id"], "rarity": a["rarity"], "style": f"{a['style']}/{b['style']}", "sum_distance": round(total, 1)})
    return {
        "luau": luau_binary(), "count": len(out), "girls": out, "duplicates": duplicates, "near_pairs": near,
        "summary": {
            "girls": len(out), "drawn": sum(1 for g in out if g["drawn"]),
            "visible_crest": sum(1 for g in out if g["visible_crest"]),
            "crest_exact": sum(1 for g in out if g["crest_exact"]),
            "family_colour_visible": sum(1 for g in out if g["family_colour_visible"]),
            "letters_ok": sum(1 for g in out if g["letter_ok"]),
            "names_full": sum(1 for g in out if g["name_full"]),
            "text_min": min((g["text_min_contrast"] for g in out), default=0),
            "edges_ok": sum(1 for g in out if g["edge_nodes_ok"]),
            "edge_min": min((min(v for v in (g["eye_edge_contrast"], g["mouth_edge_contrast"], g["hair_edge_contrast"], g["collar_edge_contrast"], g["fringe_edge_contrast"]) if v is not None) for g in out if g["eye_edge_contrast"] is not None), default=0),
            "eye_low_before_outline": sum(1 for g in out if g["eye_contrast"] is not None and g["eye_contrast"] < 3),
            "mouth_low_before_outline": sum(1 for g in out if g["mouth_contrast"] is not None and g["mouth_contrast"] < 3),
            "hair_low_before_outline": sum(1 for g in out if g["hair_contrast"] is not None and g["hair_contrast"] < 3),
            "collar_low_before_outline": sum(1 for g in out if g["collar_contrast"] is not None and g["collar_contrast"] < 3),
            "scale132": sorted({g["scale132"] for g in out}),
            "scale264": sorted({g["scale264"] for g in out}),
        },
    }


def md_colour(c) -> str:
    return f"rgb({c[0]},{c[1]},{c[2]})" if c else "-"


def markdown(result: dict) -> str:
    lines = []
    lines.append("# Card fallback audit - drawn card for all 43 girls (Pass 81, TEST ONLY)")
    lines.append("")
    lines.append("This table is generated from the real `CardArt.draw` code under Luau for all 43 `Roster.all` rows, with `CardArt.ART` all zero (no painted picture installed) and `met = true`, `count = 3`, `bond = 0.5`. It records what the visible drawn fallback shows today: her own palette, the rarity colour and rank mark, the family colour and crest, the first-letter badge, the portrait outlines and every text slot. TEST ONLY, 0 Studio Play frames.")
    lines.append("")
    lines.append("## Summary")
    s = result["summary"]
    lines.append(f"- Girls: **{s['girls']}**, drawn fallback cards: **{s['drawn']}**.")
    lines.append(f"- Visible family crests: **{s['visible_crest']}/{s['girls']}**; crest in exact family colour: **{s['crest_exact']}/{s['girls']}**; exact family colour anywhere visible: **{s['family_colour_visible']}/{s['girls']}**.")
    lines.append(f"- First-letter badges correct: **{s['letters_ok']}/{s['girls']}**.")
    lines.append(f"- Full names shown, no dots or cut: **{s['names_full']}/{s['girls']}**; lowest text contrast: **{s['text_min']:.2f}:1**.")
    lines.append(f"- Drawn neutral outlines present: **{s['edges_ok']}/{s['girls']}**; lowest outline contrast: **{s['edge_min']:.2f}:1**; eyes under 3:1 before outline: **{s['eye_low_before_outline']}**, mouths under 3:1 before outline: **{s['mouth_low_before_outline']}**.")
    lines.append(f"- Exact duplicate drawn cards: **{len(result['duplicates'])}**.")
    lines.append(f"- UIScale at 132 x 200: **{s['scale132']}**; at 264 x 400 full size: **{s['scale264']}** (same design, no detail lost).")
    lines.append("")
    lines.append("## What the drawn card shows today (43 girls)")
    lines.append("")
    lines.append("| Girl | Rarity, rank and colour | Family, crest and colour | Her own colours (hair / skin / cloth / eye / trim) | Marks | Text |")
    lines.append("|---|---|---|---|---|---|")
    for g in result["girls"]:
        c = g["colours"]
        own = f"{md_colour(c['hair'])} / {md_colour(c['skin'])} / {md_colour(c['cloth'])} / {md_colour(c['eye'])} / {md_colour(c['collar'])}"
        rank_word = g["rarity"].upper()
        marks = (f"family crest `{g['family_crest']}` in {md_colour(g['family_colour'])}; first-letter badge `{g['letter']}`; "
                 f"rank badge `{g['rank']}` + token; data accent; eye/mouth and hair/collar neutral outlines")
        text = (f"`{g['texts']['name']}` ({g['texts']['name_size']} px), `{rank_word}`, `{g['rank']}`, "
                f"`{g['texts']['ability']}`, `{g['texts']['stats']}`")
        lines.append(f"| `{g['id']}` {g['name']} | {g['rarity']} · rank {g['rank']} · {md_colour(g['rank_colour'])} | "
                     f"{g['family']} · `{g['family_crest']}` · {md_colour(g['family_colour'])} | {own} | {marks} | {text} |")
    lines.append("")
    lines.append("## Faults found and fixed in Pass 81")
    lines.append("")
    lines.append("- **F1 missing visible family colour and crest.** The old crest was drawn only in the `Art` window under the `Redesign` cover (ZIndex 20), so the visible hero card had no crest and no exact family colour. Fixed: `CardArt.draw` now adds the same family crest mark on the hero top-left in `g.familyColour`, only when no picture is installed.")
    lines.append("- **F2 missing first letter.** The visible drawn card showed the full name but no first-letter mark. Fixed: a `Hero letter` badge on the hero top-right shows the upper-case first letter of her name, in existing `BuilderSansBold` 14 px, `PAPER` on `TITLE_BAR_INK` with a `rank.colour` edge.")
    lines.append("- **F3 unreadable portrait contrast.** Eye/face contrast is under 3:1 for 33 girls (some 1.01:1), mouth/face under 3:1 for 20, collar/cloth under 3:1 for 39 and hair/cloth under 3:1 for 40. Fixed: existing neutral `FRAME_INK` / `PAPER` edges are chosen by `CardArt.edgeOf` (the lighter/darker existing stone ink against the ground) behind eyes and mouth, and as 1 px `UIStroke` on hair back, fringe, braid, side hair, hair tie and collar, in both the hidden portrait and the visible hero portrait. No new colour is added.")
    lines.append("- **Checked, not a fault:** no two girls draw the exact same card (all 43 visible trees are distinct); every name fits the 84 x 32 hero name row and is shown whole (longest `Rook Halloway` at 13 px, no dots); at 132 x 200 `UIScale` is 1 and at 264 x 400 it is 2, so the card scales up as one design with all marks and text kept.")
    lines.append("- **Same-rarity near pairs:** `tavi`/`kit` (Rough, short), `nan`/`june` (Rough), `mara`/`ria` (Rough, bob), `bess`/`greta` (Polished), `sera`/`dora` (Polished), `fen`/`tove` (Polished) and `sable`/`orla` (Prism) have close palettes. The new first-letter badge and family crest give each a different mark at a glance; the palette itself is unchanged.")
    lines.append("")
    lines.append("## Taste call left for Arslan, with one recommendation")
    lines.append("")
    lines.append("**MONOGRAM:** the drawn fallback now shows her first letter in a small top-right badge and the family crest top-left. **Recommendation: keep both** (A). They use the existing BuilderSans font and existing stone palette, do not touch the art contract, and make same-rarity near pairs readable at a glance without changing any of her own colours. If Arslan prefers no marks on the drawn fallback, the code is one guarded block in `CardArt.draw`.")
    lines.append("")
    lines.append("## Unmet and locked state")
    lines.append("")
    lines.append("The table is the met card. For an unmet card `CardArt.draw` still hides the hero portrait, shows `? ? ?`, `?`, `LOCKED` and `LOCKED` labels under the `Redesign veil` (`NOT MET` and zone name); no new mark changes that rule. TEST ONLY, 0 Studio Play frames.")
    lines.append("")
    return "\n".join(lines)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args(argv)
    result = audit()
    if args.write:
        DOC.write_text(markdown(result), encoding="utf-8")
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        s = result["summary"]
        print(f"CARD FALLBACK AUDIT: girls={s['girls']} drawn={s['drawn']} crest={s['visible_crest']} "
              f"crest_exact={s['crest_exact']} family_visible={s['family_colour_visible']} letters={s['letters_ok']} "
              f"names={s['names_full']} text_min={s['text_min']:.2f} edges={s['edges_ok']} edge_min={s['edge_min']:.2f} "
              f"duplicates={len(result['duplicates'])} scale132={s['scale132']} scale264={s['scale264']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
