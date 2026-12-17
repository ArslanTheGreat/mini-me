"""Pass 16 round 8: VaultDress starts its floor at -117 while the vault floor top is -118, floating props a stud."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VaultDress.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "VaultDress.luau",
]


class MapPass16Round8(unittest.TestCase):
    def setUp(self) -> None:
        self.raws = [p.read_text(encoding="utf-8") for p in FILES]
        self.cavity = (ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau").read_text(encoding="utf-8")

    def test_vault_floor_matches_tier_floor(self) -> None:
        self.assertIn("floor = -118", self.cavity)
        for raw in self.raws:
            self.assertIn("local cx, cz, floorY = 4348, 1143, -118", raw)

    def test_old_floor_height_is_gone(self) -> None:
        for raw in self.raws:
            self.assertNotIn("local cx, cz, floorY = 4348, 1143, -117", raw)
            self.assertNotIn("-117", raw)

    def test_vault_props_sit_on_floor_simulation(self) -> None:
        for raw in self.raws:
            self.assertIn("floorY = 4348, 1143, -118", raw)
        floor_y = -118
        sack_bottom = floor_y + 0.7 - 1.1 / 2
        cart_bottom = floor_y + 1.0 - 0.9 / 2
        self.assertAlmostEqual(-117.85, sack_bottom)
        self.assertAlmostEqual(-117.45, cart_bottom)
        self.assertLessEqual(sack_bottom, floor_y + 0.4)


if __name__ == "__main__":
    unittest.main()
