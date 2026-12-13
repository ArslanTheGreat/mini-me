"""The tree-canopy source rules: a tree stands on ground, and a hidden part is not rebuilt.

These read the two builders as text. They need no Studio, so the fault that showed as floating
tree tops near the spawn cannot come back unseen. `docs/TREE-CANOPY-FAULT.md` holds the picture
test the studio chat runs on one Play parts export.
"""
from __future__ import annotations

import re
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


if __name__ == "__main__":
    unittest.main()
