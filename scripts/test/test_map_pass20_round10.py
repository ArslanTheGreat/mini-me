"""Pass 20 round 10 (merged tree): map OreTeamInput trusts touch points, oreReach and the root class."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "Top" / "OreTeamInput.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass20Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.source = text(MAP)

    def test_reach_and_touch_point_are_guarded(self) -> None:
        self.assertIn("local function reachStuds(value)", self.source)
        self.assertIn("local n = tonumber(value)", self.source)
        self.assertIn("if n == nil or n ~= n or n == math.huge or n == -math.huge or n <= 0 then", self.source)
        self.assertIn("return 13", self.source)
        self.assertIn("local reach = reachStuds(rawReach)", self.source)
        self.assertIn('if typeof(pos) ~= "Vector2" then return end', self.source)
        self.assertIn("if pos.X ~= pos.X or pos.Y ~= pos.Y or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge then return end", self.source)
        self.assertIn('if root and not root:IsA("BasePart") then root = nil end', self.source)
        self.assertIn("selectAt(points and points[1])", self.source)
        self.assertIn("selectAt(input:GetMouseLocation())", self.source)
        self.assertIn('m:GetAttribute("OreType")', self.source)

    def test_town_dresser_is_the_npc_pass_noop(self) -> None:
        dresser = text(ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TownDresser.luau")
        map_dresser = text(ROOT / "projects" / "hidden-gems" / "Server" / "TownDresser.luau")
        self.assertEqual(dresser, map_dresser)
        self.assertNotIn("buildProp", dresser)
        self.assertIn("no welded parts added", dresser)


if __name__ == "__main__":
    unittest.main()
