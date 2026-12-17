"""World pass 1 round 16: VaultDress reads the vault chamber attributes and caps its lights."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VaultDress.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "VaultDress.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class VaultDressChamberAndLightsTest(unittest.TestCase):
    def test_vault_uses_chamber_attributes_with_finite_fallback(self) -> None:
        src = read(BETA)
        self.assertIn("local function attrNumber(model: Instance?, name: string, fallback: number): number", src)
        self.assertIn("value == value", src)
        self.assertIn('local vaultTier = workspace:FindFirstChild("VillageCavern")', src)
        self.assertIn('vaultTier = vaultTier and vaultTier:FindFirstChild("Tier_vault")', src)
        self.assertIn('cx = attrNumber(vaultTier, "ChamberX", cx)', src)
        self.assertIn('cz = attrNumber(vaultTier, "ChamberZ", cz)', src)
        self.assertIn('floorY = attrNumber(vaultTier, "FloorY", floorY)', src)

    def test_vault_lights_are_capped(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertNotIn("l.Brightness = 4.0", src)
            for value in re.findall(r"\.Brightness = ([0-9.]+)\b", src):
                self.assertLessEqual(float(value), 1.4, f"{path}: brightness {value}")
            for value in re.findall(r"\.Range = ([0-9.]+)\b", src):
                self.assertLessEqual(float(value), 32.0, f"{path}: range {value}")

    def test_map_copy_matches(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
