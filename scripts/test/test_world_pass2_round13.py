"""World pass 2 round 13: Seam Rush beacon glare must be toned down."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "SeamRush.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class SeamBeaconGlareTest(unittest.TestCase):
    def test_beacon_light_and_cap_are_toned(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local function buildBeacon(")
            end = src.index("\nend", start) + 4
            block = src[start:end]
            self.assertIn("light.Brightness = 1.15", block, path)
            self.assertIn("light.Range = 40", block, path)
            self.assertNotIn("light.Brightness = 1.6", block, path)
            self.assertNotIn("light.Range = 60", block, path)
            self.assertNotIn("255, 236, 190", block, path)
            self.assertIn("224, 204, 164", block, path)
            self.assertIn("Enum.Material.Glass", block, path)

    def test_both_copies_match_for_the_fix(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
