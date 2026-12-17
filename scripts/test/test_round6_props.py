"""Map audit round 6: ground-seated clutter and the RusticShapes boot counter close."""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SERVER = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def between(source: str, start: str, end: str) -> str:
    a = source.index(start)
    return source[a:a + source[a:].index(end) + len(end)]


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class ClutterSeatingTest(unittest.TestCase):
    def setUp(self) -> None:
        self.source = text(SERVER / "Clutter.luau")

    def test_ground_groups_snap_to_real_ground(self) -> None:
        self.assertIn("local function groundTop", self.source)
        block = between(self.source, "local function groundTop", "\nend\n")
        self.assertIn('not string.match(n, "^find ")', block,
                      "clutter must not seat on a find plinth")
        self.assertIn("not string.find(n, \"trigger\", 1, true)", block)
        for plan in ("streetPlan", "plazaPlan", "minePlan"):
            loop = self.source[self.source.index("for _, p in ipairs(" + plan + ")"):]
            loop = loop[:loop.index("\n\tend") + 5]
            self.assertIn("clusterGround(", loop, plan + " still builds at the old height")

    def test_cluster_shift_uses_the_lowest_part_extent(self) -> None:
        block = between(self.source, "local function clusterOn", "\nend\n")
        self.assertIn("low = math.min(low, p.Position.Y - half)", block)
        self.assertIn("p.CFrame = p.CFrame + Vector3.new(0, dy, 0)", block)
        self.assertIn("math.abs(r.UpVector.Y) * p.Size.Y * 0.5", block)

    def test_climb_clusters_stay_in_place(self) -> None:
        loop_at = self.source.index("for _, p in ipairs(climbPlan)")
        loop = self.source[loop_at:self.source.index("\n\tend", loop_at) + 5]
        self.assertIn("cluster(", loop)
        self.assertNotIn("clusterGround(", loop)


class ShapesBootCounterTest(unittest.TestCase):
    def setUp(self) -> None:
        self.source = text(SERVER / "RusticShapes.luau")

    def test_spot_trunk_picks_the_lowest_base(self) -> None:
        block = between(self.source, "local function spotTrunk", "\nend\n")
        self.assertIn("local best, lowBase = nil, nil", block)
        self.assertIn("local base = t.Position.Y - t.Size.Y / 2", block)
        self.assertIn("base < lowBase", block)
        self.assertNotIn("tip > top", block)

    def test_crown_guard_reads_the_tree_folder_before_bounds(self) -> None:
        block = between(self.source, "local function crownAlreadyThere", "\nend\n")
        self.assertIn("local function crownAlreadyThere(tip, trunk)", block)
        self.assertIn("d ~= trunk", block)
        self.assertIn("trunk.Parent:GetChildren()", block)
        self.assertIn("dx * dx + dz * dz <= 196", block)
        self.assertIn("workspace:GetPartBoundsInBox", block)

    def test_air_trunks_skip_spot_sections(self) -> None:
        block = between(self.source, "local function removeAirTrunks", "\nend\n")
        self.assertIn('not t:GetAttribute("HG_SpotId")', block)
        self.assertIn("isolated(t)", block)


if __name__ == "__main__":
    unittest.main()
