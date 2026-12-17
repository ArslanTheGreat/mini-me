"""Pass 20 round 9: VaultDress keeps the old 4348, 1143, -118 vault centre while VaultFix reads the real chamber."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VaultDress.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "VaultDress.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass20Round9(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_chamber_centre_comes_from_tier_attributes(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("local function attrNumber(name: string, fallback: number): number", source)
            self.assertIn('local value = chamber and chamber:GetAttribute(name)', source)
            self.assertIn('cx = attrNumber("ChamberX", 4360)', source)
            self.assertIn('cz = attrNumber("ChamberZ", 1140)', source)
            self.assertIn('floorY = attrNumber("FloorY", -118)', source)
            self.assertIn("local cx, cz, floorY = 4348, 1143, -118", source)
            start = source.index("function Vault.start()")
            self.assertLess(start, source.index('cx = attrNumber("ChamberX", 4360)'))
            self.assertLess(source.index('cx = attrNumber("ChamberX", 4360)'), source.index("-- pack walls against the rock"))

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
