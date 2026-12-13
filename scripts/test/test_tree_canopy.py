"""The tree-spot rules: a spot is not a piece of a tree, one builder owns every tree, and the doc cannot drift.

These read the data module and the builders as text. They need no Studio, so the fault that showed as
floating tree tops near the spawn, the regression that deleted the crowns which used to carry the spots,
and a second builder that starts planting trees again all fail here. `docs/TREE-CANOPY-FAULT.md` holds
the one-screen check the owner walks, and the Play check the studio chat runs on one parts export.
"""
from __future__ import annotations

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
SERVER = BETA / "src" / "server"
SPOTS = BETA / "src" / "shared" / "TreeSpots.luau"
RUSTIC = SERVER / "RusticForms.luau"
DEPTH = SERVER / "TreeDepth.luau"
DOC = ROOT / "docs" / "TREE-CANOPY-FAULT.md"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def code(path: Path) -> str:
    """The file with its comments gone, so a word in a comment is not a test hit."""
    lines = []
    for line in text(path).splitlines():
        cut = line.find("--")
        lines.append(line[:cut] if cut >= 0 else line)
    return "\n".join(lines)


def between(source: str, start: str, end: str) -> str:
    at = source.index(start)
    return source[at:source.index(end, at)]


def spot_rows() -> list[tuple[str, str, str, str]]:
    return re.findall(r'\{ id = "(T\d+)", x = ([-\d.]+), z = ([-\d.]+), y = ([-\d.]+)', text(SPOTS))


class SpotDataTest(unittest.TestCase):
    def test_the_repo_holds_one_spot_for_every_tree(self) -> None:
        rows = spot_rows()
        self.assertEqual(39, len(rows), "the spot list must hold all 39 trees")
        self.assertEqual(39, len({row[0] for row in rows}), "two spots share an id")
        for _, x, z, _y in rows:
            self.assertTrue(-6000 < float(x) < 6000 and -6000 < float(z) < 6000, "a spot is off the map")

    def test_every_spot_names_the_builder_that_plants_it(self) -> None:
        source = text(SPOTS)
        owners = set(re.findall(r'owner = "(\w+)"', source))
        self.assertTrue(owners, "no spot names an owner")
        self.assertIn("RusticForms", owners, "the 39 trees stand in the gnarled look the owner sees")
        self.assertIn('p:SetAttribute("HG_TreeOwner", row.owner)', source)
        self.assertIn("function TreeSpots.spotsFor(owner: string)", source)
        self.assertIn("TreeSpots.seed", source)

    def test_a_spot_lives_outside_the_place_geometry(self) -> None:
        source = text(SPOTS)
        self.assertIn('TreeSpots.FOLDER = "HG_TreeSpots"', source)
        self.assertIn('p.Parent = f', source)
        self.assertNotIn("HG_Town", source, "a spot must not sit inside a town folder a save can rewrite")


class OneOwnerTest(unittest.TestCase):
    """Pass 158, the owner's word: RusticForms owns every tree, and TreeDepth stands down for trees."""

    def test_every_spot_is_owned_by_the_one_builder(self) -> None:
        owners = re.findall(r'owner = "(\w+)"', text(SPOTS))
        self.assertEqual({"RusticForms"}, set(owners),
                         "a tree spot belongs to another builder; the owner said one look, one owner")
        self.assertEqual(39, len(owners), "every row must name its owner")

    def test_the_second_builder_has_no_tree_path(self) -> None:
        source = code(DEPTH)
        for banned in ('Instance.new("Part")', 'Instance.new("Part",', "TreeSpots", "Raycast",
                       "function TreeDepth.tree", "Part.new"):
            self.assertNotIn(banned, source, "TreeDepth can build a tree again: " + banned)

    def test_the_second_builder_says_that_it_stands_down(self) -> None:
        source = text(DEPTH)
        self.assertIn("stands down for trees", source, "the stand-down is silent, so nobody can see it")
        self.assertIn('FindFirstChild("HG_TreeDepth")', source, "the old forest is not removed")

    def test_the_one_builder_is_still_the_one_that_plants(self) -> None:
        rustic = text(RUSTIC)
        self.assertIn('TreeSpots.spotsFor("RusticForms")', rustic)
        self.assertIn("buildTree(Vector3.new(x, floorY - 0.6, z),", rustic)
        block = between(rustic, "for _, spot in ipairs(spots) do", "return rebuilt")
        self.assertNotIn("canopy", between(rustic, "buildTree(Vector3.new", "\n"),
                         "a gnarled tree is still placed from a crown")
        self.assertIn("held += 1", block, "the one builder cannot say why it skipped a spot")


class SpotTruthTest(unittest.TestCase):
    """One place holds the positions. The doc and the day page hold copies, and a copy must match."""

    def test_the_doc_list_matches_the_data(self) -> None:
        data = {(i, x, z, y) for i, x, z, y in spot_rows()}
        doc = re.findall(r"(T\d\d) x([-\d.]+) z([-\d.]+) y([-\d.]+)", text(DOC))
        self.assertEqual(39, len(doc), "the owner's one-screen check lost a spot")
        self.assertEqual(data, set(doc), "the doc and TreeSpots.luau disagree on a tree position")

    def test_no_other_source_file_holds_a_spot_list(self) -> None:
        for path in sorted((BETA / "src").rglob("*.luau")):
            if path == SPOTS:
                continue
            self.assertIsNone(re.search(r'id = "T\d\d"', text(path)),
                              f"{path.name} holds a second copy of the spot list")


    def test_the_crown_table_matches_the_data(self) -> None:
        """The 39-row crown table in the doc is the second copy; it must read the same numbers."""
        rows = {i: (x, z, y) for i, x, z, y in spot_rows()}
        table = re.findall(r"^\| (\d+) \| ([-\d.]+) \| ([-\d.]+) \| \d+ \| [-\d.]+ \| ([-\d.]+) \|",
                           text(DOC), re.M)
        self.assertEqual(39, len(table), "the crown table lost a row")
        for n, x, z, y in table:
            self.assertEqual(rows["T" + n.zfill(2)], (x, z, y), f"the crown table and the data disagree on T{n}")

class SpotReaderTest(unittest.TestCase):
    def test_every_tree_stands_on_the_ground(self) -> None:
        rustic = text(RUSTIC)
        self.assertIn("workspace:Raycast", rustic, "RusticForms has no ground ray")
        self.assertIn("Vector3.new(x, floorY - 0.6, z)", rustic,
                      "the gnarled tree base is not the floor the ray found")

    def test_the_old_look_is_hidden_with_one_radius(self) -> None:
        rustic = text(RUSTIC)
        self.assertIn("local HIDE_RADIUS", rustic)
        block = between(rustic, "for _, c in ipairs(canopies) do", "return rebuilt")
        self.assertEqual({"HIDE_RADIUS"}, set(re.findall(r"Magnitude < ([A-Za-z0-9_]+)", block)),
                         "the old canopies and trunks are hidden at different radii")

    def test_a_spot_held_by_a_tree_is_not_planted_twice(self) -> None:
        rustic = text(RUSTIC)
        self.assertIn('FindFirstChild("HG_TreeDepth")', rustic)
        block = between(rustic, "local taken = occupied()", "return rebuilt")
        self.assertIn("if busy then", block, "the one builder plants over a tree that is already there")


class DumpTest(unittest.TestCase):
    """The Play check itself: the owner's rule, on a small export."""

    def run_check(self, rows: list[dict]) -> int:
        sys.path.insert(0, str(ROOT / "scripts"))
        import tree_canopy_check
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "parts.json"
            path.write_text(json.dumps({"parts": rows}), encoding="utf-8")
            parts = tree_canopy_check.read(path)
        self.found = tree_canopy_check.faults(parts)
        return 1 if self.found else 0

    def row(self, name: str, y: float, visible: bool = True, x: float = 4010.0) -> dict:
        return {"path": "Workspace.HG_TreeDepth." + name, "name": name,
                "pos": [x, y, 812.0], "size": [12.0, 10.0, 12.0], "visible": visible}

    def test_a_tree_standing_on_its_trunk_passes(self) -> None:
        rows = [self.row("Tree trunk", 10.0), self.row("Canopy mid", 25.0), self.row("TreeSpot", 43.0)]
        self.assertEqual(0, self.run_check(rows))

    def test_a_canopy_with_no_trunk_fails_and_is_named(self) -> None:
        rows = [self.row("Canopy mid", 25.0)]
        self.assertEqual(1, self.run_check(rows))
        self.assertIn("Canopy mid", self.found[0])

    def test_a_hidden_canopy_is_not_counted(self) -> None:
        rows = [self.row("Canopy mid", 25.0, visible=False)]
        self.assertEqual(0, self.run_check(rows))

    def test_a_canopy_out_past_200_studs_is_not_counted(self) -> None:
        rows = [self.row("Canopy mid", 25.0, x=4300.0)]
        self.assertEqual(0, self.run_check(rows))


SHAPES = SERVER / "RusticShapes.luau"


class ShapesCrownTest(unittest.TestCase):
    """A crown is bound to the spot that built its trunk, not to a part called trunk nearby."""

    def test_a_crown_asks_its_own_spot_for_its_trunk(self) -> None:
        source = text(SHAPES)
        self.assertIn("local function spotTrunk", source, "RusticShapes has no spot-bound trunk test")
        block = between(source, "local function spotTrunk", "\nend\n")
        self.assertIn('GetAttribute("HG_SpotId") == spotName', block,
                      "a crown can still take any trunk near it")
        self.assertNotIn("TRUNK_RADIUS", block, "the crown still reads a radius, not a spot")

    def test_a_crown_comes_from_a_spot(self) -> None:
        source = text(SHAPES)
        self.assertIn("local function crownSpots", source, "no pass builds a crown per spot")
        block = between(source, "local function crownSpots", "\nend\n")
        self.assertIn('FindFirstChild("HG_TreeSpots")', block, "the spot folder is not read")
        self.assertIn('GetAttribute("HG_TreeSpot")', block, "a part that is not a spot is read as one")
        self.assertIn("spotTrunk(spot.Name, spot.Position)", block,
                      "the crown is not bound to the spot's own trunk and place")
        self.assertIn("bare += 1", block, "a spot with no trunk is not counted and not skipped")

    def test_the_old_balls_build_no_crown(self) -> None:
        block = between(text(SHAPES), 'if g.name == "crowns" then', "elseif g.name == \"clouds\"")
        self.assertNotIn("crown(", block, "an old ball still builds a crown at its own height")

    def test_every_crown_plate_sits_close_over_its_trunk(self) -> None:
        """A plate more than 8 studs over the trunk tip reads as a crown with no trunk under it."""
        block = between(text(SHAPES), "local function crown(", "\nend\n")
        self.assertIn("math.min(i * 1.3, 6.0)", block,
                      "crown plates are spaced by the canopy size, so the top plate hangs free")

    def test_the_cliff_garden_moss_crowns_are_guarded(self) -> None:
        source = text(SHAPES)
        self.assertIn("guardCliffGardens", source, "the cliff-garden moss crowns have no guard")
        block = between(source, "local function guardCliffGardens", "\nend\n")
        self.assertIn('d.Name == "Moss crown"', block, "the guard does not read the moss crowns")
        self.assertIn('SetAttribute("HG_HidBy", "RusticShapes")', block, "a hidden crown is not marked")


class EveryTrunkTest(unittest.TestCase):
    """The builder names its trunk after its spot, and a trunk in the air comes out."""

    def test_the_builder_tags_its_trunk_with_the_spot(self) -> None:
        source = text(RUSTIC)
        self.assertIn("local function buildTree(centre, scale, dead, parent, s, spotName)", source,
                      "buildTree does not know which spot it plants")
        self.assertIn('trunk:SetAttribute("HG_SpotId", spotName)', source,
                      "the trunk does not carry its spot's name")
        self.assertIn("treeFolder, s, spot.Name)", source, "the spot name is not passed to the builder")

    def test_a_trunk_in_the_air_is_removed(self) -> None:
        block = between(text(SHAPES), "local function removeAirTrunks", "\nend\n")
        self.assertIn("t:Destroy()", block, "an air trunk is left in the place")
        self.assertIn("base - ground > 2", block, "the ground test for a trunk is missing")
        self.assertIn("isolated(t)", block, "a leaning trunk that holds limbs would be removed")

