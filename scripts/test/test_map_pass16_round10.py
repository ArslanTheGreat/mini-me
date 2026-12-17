"""Pass 16 round 10: VaultFix places the narrow room's walls, beams and shaft at -117 above the -118 vault floor."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VaultFix.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "VaultFix.luau",
]


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass16Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.raws = [p.read_text(encoding="utf-8") for p in FILES]
        self.starts = []
        for raw in self.raws:
            start = raw.index("function Vault.start()")
            self.starts.append(raw[start:])

    def test_narrow_floor_matches_vault_floor(self) -> None:
        for start in self.starts:
            self.assertIn('local cx = attrNumber("ChamberX", 4360)', start)
            self.assertIn('local cz = attrNumber("ChamberZ", 1140)', start)
            self.assertIn('local floorY = attrNumber("FloorY", -118)', start)

    def test_old_floor_height_is_gone(self) -> None:
        for start in self.starts:
            self.assertNotIn("local cx, cz, floorY = 4348, 1143, -117", start)
            self.assertNotIn("-117", start)

    def test_wall_and_shaft_sit_on_floor_simulation(self) -> None:
        for start in self.starts:
            self.assertIn('local floorY = attrNumber("FloorY", -118)', start)
        floor_y = -118
        wall_bottom = floor_y + 5 - 10 / 2
        beam_bottom = floor_y + 8 - 0.7 / 2
        self.assertEqual(floor_y, wall_bottom)
        self.assertGreaterEqual(beam_bottom, floor_y)


if __name__ == "__main__":
    unittest.main()
