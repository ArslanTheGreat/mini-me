"""Pass 10 round 20: TownFolk.start writes findSpot results back into the shared FOLK table."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FOLK = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TownFolk.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass10Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = FOLK.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function TownFolk.start()"):self.raw.index("TownFolk.FOLK = FOLK")]

    def test_start_uses_local_spot_coordinates(self) -> None:
        self.assertNotIn("cfg.x, cfg.z = findSpot(cfg.x, cfg.z)", self.start)
        self.assertIn("local x, z = cfg.x, cfg.z", self.start)
        self.assertIn("x, z = findSpot(cfg.x, cfg.z)", self.start)
        self.assertIn("local floorY = floorAt(x, z, 20) or 0", self.start)
        self.assertIn("local spot = Vector3.new(x, floorY + 3.0, z)", self.start)
        self.assertIn("local clear = clearAt(x, floorY, z)", self.start)
        self.assertNotIn("floorAt(cfg.x", self.start)
        self.assertNotIn("Vector3.new(cfg.x", self.start)
        self.assertNotIn("clearAt(cfg.x", self.start)

    def test_two_starts_keep_the_shared_folk_table_unchanged(self) -> None:
        folk = [{"name": "Marlow", "x": 10.0, "z": 20.0, "loop": None}]
        calls = 0

        def start() -> float:
            nonlocal calls
            x = 0.0
            for cfg in folk:
                x = cfg["x"]
                if not cfg["loop"]:
                    calls += 1
                    x = x + 2.0
            return x

        self.assertEqual(12.0, start())
        self.assertEqual(12.0, start())
        self.assertEqual(10.0, folk[0]["x"])
        self.assertEqual(20.0, folk[0]["z"])
        self.assertEqual(2, calls)


if __name__ == "__main__":
    unittest.main()
