"""Pass 20 round 20: ZoneLight casts HumanoidRootPart to BasePart without checking its class."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ZoneLight.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "ZoneLight.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass20Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_root_must_be_a_basepart(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn('local root = ch and ch:FindFirstChild("HumanoidRootPart")', source)
            self.assertIn('local area = root and root:IsA("BasePart") and zoneOf(root.Position) or nil', source)
            self.assertNotIn("zoneOf((root :: BasePart).Position)", source)

    def test_cave_hold_and_writes_stay(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn('ZoneLight.DARK_ATTRIBUTE = "HG_DarkZone"', source)
            self.assertIn('ZoneLight.AREA_ATTRIBUTE = "HG_CaveArea"', source)
            self.assertIn("workspace:SetAttribute(ZoneLight.DARK_ATTRIBUTE, here)", source)
            self.assertNotIn("Lighting.ClockTime =", source)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
