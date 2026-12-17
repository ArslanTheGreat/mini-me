"""World pass 4 round 12: BETA VillageCavern arena floor must match the map's muted arena."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"
FLAGS = "CanCollide = false, CanQuery = false, CanTouch = false"


def lines_with(src: str, needle: str) -> list[str]:
    return [line for line in src.splitlines() if needle in line and "part(" in line]


class CavernArenaLookTest(unittest.TestCase):
    def test_beta_arena_matches_map_muted_look(self) -> None:
        for label, path in (("beta", BETA), ("map", MAP)):
            src = path.read_text(encoding="utf-8")
            floor = lines_with(src, '"Arena floor"')
            inset = lines_with(src, '"Arena inset"')
            rim = lines_with(src, '"Arena rim"')
            self.assertTrue(floor and "Color3.fromRGB(112, 116, 122)" in floor[0], f"{label} arena floor color")
            self.assertTrue(floor and "Enum.Material.Slate" in floor[0], f"{label} arena floor slate")
            self.assertTrue(inset and "Color3.fromRGB(132, 136, 142)" in inset[0], f"{label} arena inset color")
            self.assertTrue(inset and FLAGS in inset[0], f"{label} arena inset non-blocking")
            self.assertEqual(len(rim), 2, f"{label} two arena rim lines")
            for line in rim:
                self.assertTrue("Color3.fromRGB(110, 92, 160)" in line, f"{label} arena rim color")
                self.assertTrue("Enum.Material.Glass" in line, f"{label} arena rim glass")
                self.assertTrue("Transparency = 0.55" in line, f"{label} arena rim transparency")
                self.assertTrue(FLAGS in line, f"{label} arena rim non-blocking")

    def test_stage_light_and_older_bright_rim_removed(self) -> None:
        for label, path in (("beta", BETA), ("map", MAP)):
            src = path.read_text(encoding="utf-8")
            self.assertTrue("Color3.fromRGB(150, 120, 220)" not in src, f"{label} old violet rim gone")
            self.assertTrue("stageLight.Brightness = 0.35" in src, f"{label} stage light stays")
            self.assertTrue("stageLight.Range = 28" in src, f"{label} stage range stays")


if __name__ == "__main__":
    unittest.main()
