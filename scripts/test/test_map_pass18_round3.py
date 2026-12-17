"""Pass 18 round 3: VaultFix narrow walls hardcode the wrong vault centre and close the east doorway."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VaultFix.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "VaultFix.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass18Round3(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_centre_comes_from_tier_attributes(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn('local function attrNumber(name: string, fallback: number): number', source)
            self.assertIn('local cx = attrNumber("ChamberX", 4360)', source)
            self.assertIn('local cz = attrNumber("ChamberZ", 1140)', source)
            self.assertIn('local floorY = attrNumber("FloorY", -118)', source)
            self.assertNotIn("local cx, cz, floorY = 4348, 1143, -118", source)

    def test_east_doorway_stays_open_at_landing(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("local DOORWAY_Z = 1135", source)
            self.assertIn("if side == 1 and math.abs(z - DOORWAY_Z) <= 2.6 then", source)
            self.assertIn("math.abs(z - DOORWAY_Z) <= 5", source)
            self.assertIn("CFrame.new(cx, floorY + 13, cz)", source)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
