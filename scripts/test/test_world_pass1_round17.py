"""World pass 1 round 17: VaultFix reads vault chamber attributes and caps the shaft light."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VaultFix.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "VaultFix.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class VaultFixChamberAndLightTest(unittest.TestCase):
    def test_narrow_room_uses_tier_attributes(self) -> None:
        src = read(BETA)
        self.assertIn("local function attrNumber(model: Instance?, name: string, fallback: number): number", src)
        self.assertIn('cx = attrNumber(t, "ChamberX", cx)', src)
        self.assertIn('cz = attrNumber(t, "ChamberZ", cz)', src)
        self.assertIn('floorY = attrNumber(t, "FloorY", floorY)', src)
        self.assertIn("shaft.CFrame = CFrame.new(cx, floorY + 13, cz)", src)
        self.assertNotIn("CFrame.new(4348, floorY + 13, 1140)", src)

    def test_shaft_light_is_capped(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            for value in re.findall(r"\.Range = ([0-9.]+)\b", src):
                self.assertLessEqual(float(value), 30.0, f"{path}: range {value}")
            for value in re.findall(r"\.Brightness = ([0-9.]+)\b", src):
                self.assertLessEqual(float(value), 1.4, f"{path}: brightness {value}")
            self.assertNotIn("range 36", src, path)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
