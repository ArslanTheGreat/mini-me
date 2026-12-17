"""Guard: the numbers in the place contract must match the numbers in the code.

`docs/PLACE-CONTRACT.md` holds the agreed value, the file and the line. This test reads that
table and measures each row in the Luau source, so a rebuild cannot silently undo a fix.

A row in state `open` is a fix that is agreed but not in `src` yet: it prints `DRIFT` and the
suite stays green. A row in state `locked` fails on any other number. An `open` row that has
started to match fails too, so the row cannot stay open after the fix lands.
"""
from __future__ import annotations

import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTRACT = ROOT / "docs" / "PLACE-CONTRACT.md"
DOORS = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TravelDoors.luau"
WELL = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DeepWell.luau"
CAVERN = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
MINING = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
LOCOMOTION = BETA / "shared" / "LocomotionSet.luau"
PICKAXE = BETA / "shared" / "Pickaxe.luau"
PICKAXE_TIERS = BETA / "shared" / "PickaxeTiers.luau"
PICKAXE_CLIP = BETA / "shared" / "PickaxeClip.luau"
ORE_NODES = BETA / "server" / "OreNodes.luau"
CREATURE = BETA / "server" / "CreatureLife.luau"

TOLERANCE = 0.005
CAPTURE_PATH = re.compile(r"`(captures/p\d+/[^`\s]+\.(?:jpg|jpeg|png|webp|gif|md|txt|mp4|json))`")


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def number(pattern: str, source: str, what: str) -> float:
    found = re.search(pattern, source)
    if not found:
        raise AssertionError("cannot read %s from the source" % what)
    return float(found.group(1))


def evidence_section(source: str) -> str:
    """The Evidence table section of the place contract, or an empty string."""
    found = re.search(r"^## Evidence.*?(?=^## |\Z)", source, re.S | re.M)
    return found.group(0) if found else ""


def capture_paths(source: str) -> list[str]:
    """Every explicit capture path named in the contract evidence table."""
    return CAPTURE_PATH.findall(evidence_section(source))


def missing_captures(source: str, root: Path = ROOT) -> list[str]:
    """One line per explicit capture path in the evidence table that is not in the repo."""
    return ["%s is named in the contract evidence table but is not in the repo" % path
            for path in capture_paths(source) if not (root / path).is_file()]


def rows() -> list[dict]:
    """Every row of the contract table, in file order."""
    found = re.search(r"^## Rows$(.*?)^## ", text(CONTRACT), re.S | re.M)
    if not found:
        raise AssertionError("the Rows table is missing from PLACE-CONTRACT.md")
    table = []
    for line in found.group(1).splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 6 or cells[0] in ("id", "") or set(cells[0]) <= set("- "):
            continue
        table.append({"id": cells[0], "agreed": cells[1], "code": cells[2], "line": int(cells[3]),
                      "how": cells[4], "state": cells[5]})
    if not table:
        raise AssertionError("the Rows table in PLACE-CONTRACT.md is empty")
    return table


def door_clear() -> float:
    source = text(DOORS)
    height = number(r"height = ([0-9.]+),\s*--", source, "Cfg.height")
    lintel = number(r"lintel = ([0-9.]+),", source, "Cfg.lintel")
    # The frame is built from the ground up: the Sill is a part of `piece` at `at(0, y, 0)`.
    sill = re.search(r'piece\(model, "Sill", Vector3\.new\(w, ([0-9.]+), post \* [0-9.]+\)'
                     r', at\(0, ([0-9.]+), 0\)', source)
    if not sill:
        raise AssertionError("cannot read the Sill from TravelDoors")
    sill_top = float(sill.group(2)) + float(sill.group(1)) / 2
    return height - lintel - sill_top


def well_lip() -> float:
    """Top of the Portal step above the street: its centre plus half its height."""
    source = text(WELL)
    found = re.search(r'"Portal step", Vector3\.new\([0-9.]+, ([0-9.]+), [0-9.]+\)'
                      r', CFrame\.new\(centre \+ Vector3\.new\(0, ([0-9.]+), 0\)\)', source)
    if not found:
        raise AssertionError("cannot read the Portal step from DeepWell")
    return float(found.group(2)) + float(found.group(1)) / 2


def relative(source: str, part: str) -> float:
    """Underside of a mouth part, relative to the mouth floor (`base` or `mouthY`)."""
    block = re.search(r'"%s", Vector3\.new\([0-9.]+, ([0-9.]+), [0-9.]+\)'
                      r", CFrame\.new\([^,]+, (?:base|mouthY) \+ ([0-9.]+)" % re.escape(part), source)
    if not block:
        raise AssertionError("cannot read %s at the mine mouth" % part)
    height, centre = float(block.group(1)), float(block.group(2))
    return centre - height / 2


def mouth_headroom() -> float:
    """Floor to the lowest thing over the walk: the lamp, then the two lintel stones."""
    source = text(CAVERN)
    landing = re.search(r'"Landing", Vector3\.new\([0-9.]+, ([0-9.]+), [0-9.]+\)'
                        r", CFrame\.new\(Cavern\.ENTRY\.X, mouthY - ([0-9.]+)", source)
    if not landing:
        raise AssertionError("cannot read the mouth Landing")
    landing_top = -float(landing.group(2)) + float(landing.group(1)) / 2
    low = min(relative(source, name) for name in ("Mouth lamp", "Chipped lintel", "Lintel chip"))
    return low - landing_top


def strike_gate() -> tuple[bool, str]:
    """Does `strike` refuse a bare hand before any effect and still gate on seam tier?"""
    source = text(MINING)
    start = source.index("function PhysicalMining.strike")
    # b8d5b427 (Round 12 source sync) added the ore-node branch before the seam path, and its
    # `Mine_SwingAt` write is now the first effect in the function. The bare hand is still refused
    # before every effect; the seam tier gate is measured from the seam lookup to the seam's own
    # first effect, so the ore-node path cannot hide it.
    seam = source.index("local seam, _score", start)
    effects = [index for index in (source.find('player:SetAttribute("Mine_SwingAt"', start),
                                   source.find('seam:SetAttribute("MineStr"', start),
                                   source.find("cracks(seam", start)) if index != -1]
    if not effects:
        raise AssertionError("cannot read the effects of PhysicalMining.strike")
    zone = source[start:min(effects)]
    seam_effects = [index for index in effects if index > seam]
    if not seam_effects:
        raise AssertionError("cannot read the seam effects of PhysicalMining.strike")
    seam_zone = source[seam:min(seam_effects)]
    bare = "if not hasPickaxe then" in zone and "a bare hand cannot cut a seam; hold a pickaxe" in zone
    if not bare:
        return False, "strike does not refuse a bare hand before the first effect"
    if "if not PickaxeHit.powerMeets(tierPick, need) then" not in seam_zone or "This seam needs a " not in seam_zone:
        return False, "strike has no seam tier gate before the first effect"
    if "if hasPickaxe and pick >= 2 and hits % 3 == 0 then" not in source:
        return False, "strike applies the pick tier bonus without a pickaxe"
    if "local hasPickaxe = pickaxeInHand(player) ~= nil" not in source:
        return False, "strike does not read whether a pickaxe is in the hand"
    return True, "bare hand refused before any effect; a pickaxe is required and the seam tier still gates"


def adopt_branch() -> str:
    """The door that already stands must be found by name and given its travel attributes."""
    source = text(DOORS)
    block = re.search(r"local function buildDoor.*?\n\tlocal w, h = Cfg\.width", source, re.S)
    if not block:
        raise AssertionError("cannot find buildDoor")
    return block.group(0)


def rift_blades() -> float:
    """How many blades the door rift turns with: pass 145 replaced the three-band swirl."""
    return number(r"blades = ([0-9]+),", text(DOORS), "Cfg.portal.blades")


def locomotion_clips() -> float:
    """How many clips the player's locomotion set owns, in play order."""
    found = re.search(r"LocomotionSet\.ORDER = \{([^}]*)\}", text(LOCOMOTION))
    if not found:
        raise AssertionError("cannot read LocomotionSet.ORDER")
    return float(len([name for name in found.group(1).split(",") if name.strip()]))


def pickaxe_model() -> float:
    return number(r"asset = ([0-9]+),", text(PICKAXE_TIERS), "PickaxeTiers.mesh.asset")


def pickaxe_contact_frame() -> float:
    return number(r"PickaxeClip\.CONTACT_FRAME = ([0-9]+)", text(PICKAXE_CLIP),
                  "PickaxeClip.CONTACT_FRAME")


def ore_nodes_per_map() -> float:
    return number(r"OreNodes\.SIX = ([0-9]+)", text(ORE_NODES), "OreNodes.SIX")


def creature_kinds() -> float:
    """The rows of CreatureLife's KINDS table, one row a kind."""
    found = re.search(r"local KINDS = \{(.*?)\n\}", text(CREATURE), re.S)
    if not found:
        raise AssertionError("cannot read the KINDS table from CreatureLife")
    return float(len(re.findall(r"^\t\w+ = \{ speed = ", found.group(1), re.M)))


def check_spawn_freeze(row: dict) -> tuple[bool, str]:
    """A player's own character is never handed to the creature rig."""
    source = text(CREATURE)
    holds = belongs = 0
    for name in ("collect", "prepareRig"):
        block = re.search(r"(?:local )?function %s\(([^)]*)\)" % name, source)
        if not block:
            return False, "%s() is missing from CreatureLife" % name
        body = source[block.end():block.end() + 2000]
        guards = body.count("belongsToPlayer(")
        belongs += guards
        holds += 1 if guards else 0
    ok = holds == 2 and belongs >= 2
    return ok, ("%s guards its own path with belongsToPlayer" % ", ".join(("collect", "prepareRig"))
                if ok else "a player's rig can still be prepared as a creature")


def check_pickaxe_grip(row: dict) -> tuple[bool, str]:
    """The tool hangs from one Motor6D named HGGrip, RightHand to Handle."""
    source = text(PICKAXE)
    ok = ('joint.Name = "HGGrip"' in source and 'Instance.new("Motor6D")' in source
          and "joint.Part0 = hand" in source and "joint.Part1 = handle" in source)
    return ok, ("Motor6D HGGrip, Part0 RightHand, Part1 Handle" if ok
                else "no Motor6D named HGGrip from the hand to the handle")


SPECIAL = {
    "door-adopt": None,
    "bare-hands-mine": None,
    "spawn-freeze": check_spawn_freeze,
    "pickaxe-grip": check_pickaxe_grip,
}

ULTIMATE = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Ultimate.luau"


def ultimate_number(pattern: str, what: str) -> float:
    return number(pattern, text(ULTIMATE), what)


def ultimate_cap() -> float:
    return ultimate_number(r"cap = ([0-9]+),", "Ultimate.CHARGE.cap")


def ultimate_cooldown() -> float:
    return ultimate_number(r"Ultimate\.COOLDOWN = ([0-9.]+)", "Ultimate.COOLDOWN")


def ultimate_cinematic() -> float:
    return ultimate_number(r"Ultimate\.CINEMATIC = ([0-9.]+)", "Ultimate.CINEMATIC")


def ultimate_bar() -> float:
    """The bar's width, with the height and the text size held to the UI contract beside it."""
    source = text(ULTIMATE)
    height = number(r"\theight = ([0-9]+),", source, "Ultimate.SHOW.height")
    size = number(r"\ttext = ([0-9]+),", source, "Ultimate.SHOW.text")
    if (height, size) != (44.0, 12.0):
        raise AssertionError("Ultimate.SHOW is %s tall at %s px, not 44 at 12" % (height, size))
    return number(r"\twidth = ([0-9]+),", source, "Ultimate.SHOW.width")


def ultimate_wired() -> float:
    """How many families say `wired = true`."""
    return float(text(ULTIMATE).count("wired = true"))


READERS = {
    "ultimate-wired": ultimate_wired,
    "ultimate-cap": ultimate_cap,
    "ultimate-cooldown": ultimate_cooldown,
    "ultimate-cinematic": ultimate_cinematic,
    "ultimate-bar": ultimate_bar,
    "rift-blades": rift_blades,
    "door-clear": door_clear,
    "well-lip": well_lip,
    "mouth-headroom": mouth_headroom,
    "locomotion-clips": locomotion_clips,
    "pickaxe-model": pickaxe_model,
    "pickaxe-contact-frame": pickaxe_contact_frame,
    "ore-nodes-per-map": ore_nodes_per_map,
    "creature-kinds": creature_kinds,
}


class ContractTable(unittest.TestCase):
    def test_every_row_names_a_place_and_a_line_that_exists(self) -> None:
        for row in rows():
            with self.subTest(row["id"]):
                path = ROOT / row["code"]
                self.assertTrue(path.is_file(), "%s is missing" % row["code"])
                self.assertGreaterEqual(row["line"], 1)
                self.assertLessEqual(row["line"], len(text(path).splitlines()))
                self.assertIn(row["id"], set(READERS) | set(SPECIAL),
                              "%s has no reader" % row["id"])

    def test_the_contract_capture_paths_exist(self) -> None:
        found = missing_captures(text(CONTRACT))
        self.assertEqual([], found, "\n" + "\n".join(found))

    def test_a_missing_capture_path_fails(self) -> None:
        markdown = ("## Evidence\n\n| row | capture |\n| --- | --- |\n"
                    "| x | `captures/p148/bar.jpg` - gone |\n\n## Next\n")
        with tempfile.TemporaryDirectory() as hold:
            found = missing_captures(markdown, Path(hold))
        self.assertEqual(1, len(found), found)
        self.assertIn("captures/p148/bar.jpg", found[0])
        self.assertIn("not in the repo", found[0])

    def test_rows_match_the_code(self) -> None:
        for row in rows():
            with self.subTest(row["id"]):
                if row["id"] == "door-adopt":
                    self.check_adopt(row)
                    continue
                if row["id"] == "bare-hands-mine":
                    self.check_bare_hands(row)
                    continue
                if SPECIAL.get(row["id"]):
                    ok, real = SPECIAL[row["id"]](row)
                    if row["state"] == "locked":
                        self.assertTrue(ok, "%s: %s" % (row["id"], real))
                    elif ok:
                        self.fail("%s now holds (%s): change its state to locked"
                                  % (row["id"], real))
                    else:
                        print("DRIFT %s: agreed %s, code %s" % (row["id"], row["agreed"], real))
                    continue
                live = READERS[row["id"]]()
                agreed = float(row["agreed"])
                same = abs(live - agreed) <= TOLERANCE
                if row["state"] == "locked":
                    self.assertTrue(same, "%s: agreed %.2f, code %.2f" % (row["id"], agreed, live))
                elif same:
                    self.fail("%s now reads %.2f, so the fix is in: change its state to locked"
                              % (row["id"], live))
                else:
                    print("DRIFT %s: agreed %.2f, code %.2f (%s line %d)"
                          % (row["id"], agreed, live, row["code"], row["line"]))

    def check_bare_hands(self, row: dict) -> None:
        ok, real = strike_gate()
        if row["state"] == "locked":
            self.assertTrue(ok, "bare-hands-mine: %s" % real)
        elif ok:
            self.fail("bare-hands-mine now holds (%s): change its state to locked" % real)
        else:
            print("DRIFT bare-hands-mine: agreed %s, code %s (%s line %d)"
                  % (row["agreed"], real, row["code"], row["line"]))

    def check_adopt(self, row: dict) -> None:
        branch = adopt_branch()
        adopted = ('FindFirstChild("Door_" .. door.key)' in branch
                   and 'SetAttribute("TravelPlaceId"' in branch
                   and "adopted += 1" in text(DOORS))
        if row["state"] == "locked":
            self.assertTrue(adopted, "buildDoor still returns an existing door untouched")
        elif adopted:
            self.fail("buildDoor now adopts an existing door: change door-adopt to locked")
        else:
            print("DRIFT door-adopt: buildDoor returns an existing door untouched (%s line %d)"
                  % (row["code"], row["line"]))


if __name__ == "__main__":
    unittest.main()
