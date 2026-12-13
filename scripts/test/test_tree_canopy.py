"""The tree-spot rules: a spot is not a piece of a tree, and every tree stands on its own ground.

These read the data module and the two builders as text. They need no Studio, so the fault that showed
as floating tree tops near the spawn, and the regression that deleted the crowns which used to carry
the spots, cannot come back unseen. `docs/TREE-CANOPY-FAULT.md` holds the picture test the studio chat
runs on one Play parts export.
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


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def between(source: str, start: str, end: str) -> str:
    at = source.index(start)
    return source[at:source.index(end, at)]


class SpotDataTest(unittest.TestCase):
    def test_the_repo_holds_one_spot_for_every_tree(self) -> None:
        rows = re.findall(r'\{ id = "(T\d+)", x = ([-\d.]+), z = ([-\d.]+), y = ([-\d.]+)', text(SPOTS))
        self.assertEqual(39, len(rows), "the spot list must hold all 39 trees")
        self.assertEqual(39, len({row[0] for row in rows}), "two spots share an id")
        for _, x, z, y in rows:
            self.assertTrue(-6000 < float(x) < 6000 and -6000 < float(z) < 6000, "a spot is off the map")

    def test_every_spot_names_the_builder_that_plants_it(self) -> None:
        source = text(SPOTS)
        owners = set(re.findall(r'owner = "(\w+)"', source))
        self.assertTrue(owners, "no spot names an owner")
        self.assertLessEqual(owners, {"RusticForms", "TreeDepth"}, "an owner is not one of the two builders")
        self.assertIn("RusticForms", owners, "the 39 trees stand in the gnarled look the owner sees")
        self.assertIn('p:SetAttribute("HG_TreeOwner", row.owner)', source)
        self.assertIn("function TreeSpots.spotsFor(owner: string)", source)
        self.assertIn("TreeSpots.seed", source)

    def test_a_spot_lives_outside_the_place_geometry(self) -> None:
        source = text(SPOTS)
        self.assertIn('TreeSpots.FOLDER = "HG_TreeSpots"', source)
        self.assertIn('p.Parent = f', source)
        self.assertNotIn("HG_Town", source, "a spot must not sit inside a town folder a save can rewrite")


class SpotReaderTest(unittest.TestCase):
    def test_no_builder_takes_a_spot_from_a_crown(self) -> None:
        rustic = text(RUSTIC)
        self.assertIn('TreeSpots.spotsFor("RusticForms")', rustic)
        call = between(rustic, "buildTree(Vector3.new", "\n")
        self.assertNotIn("canopy", call, "a gnarled tree is still placed from a crown")
        depth = text(DEPTH)
        self.assertIn('TreeSpots.spotsFor("TreeDepth")', depth)
        self.assertIn("plantAt(x, z, floor)", depth, "TreeDepth does not plant at the spot's x and z")
        for line in depth.splitlines():
            if "plantAt(" in line and "function" not in line:
                self.assertNotIn("d.Position", line, "TreeDepth still takes a spot from a canopy")

    def test_every_tree_stands_on_the_ground(self) -> None:
        self.assertIn("workspace:Raycast", text(RUSTIC), "RusticForms has no ground ray")
        self.assertIn("workspace:Raycast", text(DEPTH), "TreeDepth has no ground ray")
        self.assertIn("Vector3.new(x, floorY - 0.6, z)", text(RUSTIC),
                      "the gnarled tree base is not the floor the ray found")
        self.assertIn("Vector3.new(x, floor - 0.6, z)", text(DEPTH),
                      "the TreeDepth base is not the floor the ray found")

    def test_the_old_look_is_hidden_with_one_radius(self) -> None:
        rustic = text(RUSTIC)
        self.assertIn("local HIDE_RADIUS", rustic)
        block = between(rustic, "for _, c in ipairs(canopies) do", "return rebuilt")
        self.assertEqual({"HIDE_RADIUS"}, set(re.findall(r"Magnitude < ([A-Za-z0-9_]+)", block)),
                         "the old canopies and trunks are hidden at different radii")

    def test_the_two_builders_still_skip_each_others_spots(self) -> None:
        self.assertIn('FindFirstChild("HG_TreeDepth")', text(RUSTIC),
                      "RusticForms does not look at the trees TreeDepth planted")
        self.assertIn('FindFirstChild("HG_RusticLook")', text(DEPTH),
                      "TreeDepth does not look at the gnarled trees")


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


if __name__ == "__main__":
    unittest.main()

SHAPES = SERVER / "RusticShapes.luau"


class ShapesCrownTest(unittest.TestCase):
    """The crown plates stand on a trunk that stands on its own ground, and the cliff gardens too."""

    def test_a_crown_asks_for_a_trunk_spot(self) -> None:
        source = text(SHAPES)
        self.assertIn("local function crownSpot", source, "RusticShapes has no trunk test")
        self.assertIn("workspace:Raycast", source, "RusticShapes has no ground ray")
        block = between(source, 'if g.name == "crowns" then', 'elseif g.name == "clouds"')
        self.assertIn("local spot = crownSpot(d.Position)", block, "a crown is built without asking")
        self.assertIn("crown(spot, d.Size, s)", block, "the crown is not built on the trunk's spot")
        self.assertNotIn("crown(d.Position", block, "the crown is still built at the old canopy's height")

    def test_a_crown_with_no_trunk_is_not_built(self) -> None:
        block = between(text(SHAPES), 'if g.name == "crowns" then', "hidden += 1")
        self.assertIn("uncrowned += 1", block, "a crown with no trunk is not counted and not skipped")
        self.assertIn("d.Transparency = 1", block, "the old ball is left in the picture")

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


