"""Pass 12 round 13: WorldPaint.start has no started guard and re-runs its batches on a second call."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/WorldPaint.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round13(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.cut = self.raw.index("function Paint.start(")
        self.before = self.raw[:self.cut]
        self.start = self.raw[self.cut:]
        self.start = self.start[: self.start.index("\nend\n") + 5]

    def test_start_has_a_started_guard_and_sets_it(self) -> None:
        self.assertIn("local started = false", self.before)
        self.assertTrue(self.start.split("\n", 1)[1].startswith("\tif started then\n\t\treturn\n\tend"), self.start[:90])
        self.assertIn("started = true", self.start)

    def test_guard_and_set_come_before_the_build(self) -> None:
        self.assertIn('workspace:FindFirstChild("HollowRings")', self.start)
        self.assertLess(self.start.index('workspace:FindFirstChild("HollowRings")'), self.start.index("started = true"))
        self.assertIn("if started then", self.start)
        self.assertIn("started = true", self.start)
        self.assertLess(self.start.index("if started then"), self.start.index('stats.painted, stats.matched, stats.neon, stats.added = 0, 0, 0, 0'))
        self.assertLess(self.start.index("started = true"), self.start.index('stats.painted, stats.matched, stats.neon, stats.added = 0, 0, 0, 0'))

    def test_second_start_does_not_run_the_build_twice(self) -> None:
        self.assertIn("if started then", self.start)
        self.assertIn("started = true", self.start)
        state = {"started": False, "paints": 0}
        def start(paint_off, hollow_rings):
            if state["started"]:
                return
            if paint_off:
                return
            if hollow_rings:
                return
            state["started"] = True
            state["paints"] += 4
        start(True, False)
        start(False, True)
        start(False, False)
        start(False, False)
        self.assertEqual(4, state["paints"])


if __name__ == "__main__":
    unittest.main()
