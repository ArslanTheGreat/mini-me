"""The tree-canopy source rules: a tree stands on ground, and a hidden part is not rebuilt.

These read the two builders as text. They need no Studio, so the fault that showed as floating
tree tops near the spawn cannot come back unseen. `docs/TREE-CANOPY-FAULT.md` holds the picture
test the studio chat runs on one Play parts export.
"""
from __future__ import annotations

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SERVER = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"
RUSTIC = SERVER / "RusticForms.luau"
DEPTH = SERVER / "TreeDepth.luau"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def between(source: str, start: str, end: str) -> str:
    """The text from `start` to the next `end`, so a rule reads one function at a time."""
    at = source.index(start)
    return source[at:source.index(end, at)]


class GroundTest(unittest.TestCase):
    def test_every_gnarled_tree_is_built_on_ground(self) -> None:
        source = text(RUSTIC)
        self.assertIn("workspace:Raycast", source, "RusticForms has no ground ray")
        self.assertNotIn("canopy.Position - Vector3", source,
                         "a tree base is still taken from the canopy's height")
        call = between(source, "buildTree(Vector3.new", ")\n")
        self.assertIn("floorY", call, "the tree base is not the floor the ray found")
        block = between(source, "function Forms.trees()", "\n-- ---------")
        self.assertIn("local floorY = groundUnder(", block, "Forms.trees does not probe the ground")
        self.assertIn("if floorY then", block, "a tree is built whether or not there is ground")

    def test_a_marker_is_not_a_canopy(self) -> None:
        source = text(RUSTIC)
        looks = between(source, "local function looksLikeCanopy", "\nend\n")
        self.assertIn("math.max(s.X, s.Z) < 5", looks,
                      "a 1-stud TreeSpot marker would still become a tree 40 studs up")


class HiddenTest(unittest.TestCase):
    def test_a_hidden_part_is_not_rebuilt(self) -> None:
        rustic = text(RUSTIC)
        collect = between(rustic, "local function collect", "\n-- one gnarled tree")
        self.assertIn("Transparency < 1", collect, "collect reads a hidden canopy as a live one")
        self.assertIn('GetAttribute("HG_HidBy")', collect, "collect ignores the hidden marker")
        depth = text(DEPTH)
        self.assertIn('d:GetAttribute("HG_HidBy") == nil', depth,
                      "TreeDepth plants under a canopy another pass hid")


class RadiusTest(unittest.TestCase):
    def test_crown_and_trunk_share_one_radius(self) -> None:
        block = between(text(RUSTIC), "function Forms.trees()", "\n-- ---------")
        self.assertIn("local HIDE_RADIUS", text(RUSTIC), "no single radius constant")
        radii = re.findall(r"Magnitude < ([A-Za-z0-9_]+)", block)
        self.assertTrue(radii, "no proximity test in Forms.trees")
        self.assertEqual({"HIDE_RADIUS"}, set(radii),
                         "a crown and a trunk are hidden at different radii: %s" % sorted(set(radii)))
        self.assertEqual(2, block.count("hide("), "the crown and the trunk are not hidden by one rule")


class OwnershipTest(unittest.TestCase):
    """One spot, one tree: the second builder skips a spot the first already filled."""

    def test_rusticforms_skips_a_spot_treedepth_filled(self) -> None:
        source = text(RUSTIC)
        self.assertIn('FindFirstChild("HG_TreeDepth")', source,
                      "RusticForms does not look at the trees TreeDepth planted")
        self.assertIn("local taken = occupied()", source, "RusticForms does not ask which spots are taken")
        block = between(source, "if not done then", "table.insert(handled")
        self.assertIn("ipairs(taken)", block, "a taken spot is still built on")

    def test_treedepth_skips_a_spot_rusticforms_filled(self) -> None:
        source = text(DEPTH)
        self.assertIn('FindFirstChild("HG_RusticLook")', source,
                      "TreeDepth does not look at the gnarled trees")
        self.assertIn("for _, d in ipairs(free) do", source,
                      "TreeDepth plants on a spot a gnarled tree already holds")


class SkipTest(unittest.TestCase):
    def test_a_skipped_canopy_is_hidden_in_the_same_step(self) -> None:
        source = text(DEPTH)
        lines = source.splitlines()
        for i, line in enumerate(lines):
            if "table.insert(skippedList" in line:
                near = "\n".join(lines[max(0, i - 3):i + 1])
                self.assertIn("hideSkipped(d)", near,
                              "a skipped canopy is left visible at line %d" % (i + 1))
        self.assertIn('SetAttribute("HG_HidBy", "TreeDepth")', source)

    def test_a_replacement_stays_near_the_skip(self) -> None:
        source = text(DEPTH)
        self.assertIn("ipairs({ 4, 6, 8 })", source,
                      "a replacement may still grow 44 studs away from the skipped spot")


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
