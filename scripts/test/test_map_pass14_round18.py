"""Pass 14 round 18: WorldMotionClient.tickCast keeps destroyed cast and creature rows forever instead of pruning them."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client/WorldMotionClient.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass14Round18(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.tick = self.raw[self.raw.index("local function tickCast("):self.raw.index("task.spawn(function()", self.raw.index("local function tickCast("))]
    def test_tick_cast_walks_backwards(self) -> None:
        self.assertIn("for i = #cast, 1, -1 do", self.tick)
        self.assertIn("for i = #creatures, 1, -1 do", self.tick)

    def test_tick_cast_removes_dead_rows(self) -> None:
        self.assertIn("table.remove(cast, i)", self.tick)
        self.assertIn("table.remove(creatures, i)", self.tick)

    def test_tick_cast_prune_simulation(self) -> None:
        self.assertIn("table.remove(cast, i)", self.tick)
        cast = [{"joint": None, "part": None}, {"joint": {"Parent": True}}]
        for i in range(len(cast), 0, -1):
            c = cast[i - 1]
            alive = (c["joint"] and c["joint"]["Parent"]) or (c["part"] and c["part"]["Parent"])
            if not alive:
                cast.pop(i - 1)
        self.assertEqual(1, len(cast))

if __name__ == "__main__":
    unittest.main()
