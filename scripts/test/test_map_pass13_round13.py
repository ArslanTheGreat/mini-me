"""Pass 13 round 13: WorldMotionClient.tick keeps destroyed parts in the moving list forever, so dead parts are walked every tick and counts stay high."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client/WorldMotionClient.luau"

@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass13Round13(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.tick = raw[raw.index("local function tick(t)"):raw.index("-- ---------------------------------------------------------------- the cast")]

    def test_tick_walks_moving_backwards_and_removes(self) -> None:
        self.assertIn("for i = #moving, 1, -1 do", self.tick)
        self.assertIn("table.remove(moving, i)", self.tick)

    def test_destroyed_part_clears_seen_and_count(self) -> None:
        self.assertIn("if not p.Parent then", self.tick)
        dead = self.tick[self.tick.index("if not p.Parent then"):]
        dead = dead[:dead.index("else")]
        self.assertIn("seen[p] = nil", dead)
        self.assertIn("counts[m.kind] = math.max(0, (counts[m.kind] or 1) - 1)", dead)

    def test_prune_simulation(self) -> None:
        self.assertIn("table.remove(moving, i)", self.tick)
        parts = {"alive": True, "dead": None}
        moving = [{"kind": "water", "part": "alive"}, {"kind": "wind", "part": "dead"}]
        counts = {"water": 1, "wind": 1}
        seen = {"alive": True, "dead": True}
        for i in range(len(moving), 0, -1):
            m = moving[i - 1]
            p = m["part"]
            if not parts[p]:
                seen[p] = None
                counts[m["kind"]] = max(0, counts[m["kind"]] - 1)
                moving.pop(i - 1)
        self.assertEqual(1, len(moving))
        self.assertEqual(0, counts["wind"])
        self.assertIsNone(seen.get("dead"))


if __name__ == "__main__":
    unittest.main()
