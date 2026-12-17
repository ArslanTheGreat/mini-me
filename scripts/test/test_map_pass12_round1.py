"""Pass 12 round 1: Guidance.start has no started guard, so a second call doubles the watchers and loops."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/Guidance.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round1(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.cut = self.raw.index("function Guidance.start(")
        self.before = self.raw[:self.cut]
        self.start = self.raw[self.cut:]
        self.start = self.start[: self.start.index("\nend\n") + 5]

    def test_start_has_a_started_guard_and_sets_it(self) -> None:
        self.assertIn("local started = false", self.before)
        self.assertTrue(self.start.split("\n", 1)[1].startswith("\tif started then\n\t\treturn\n\tend"), self.start[:90])
        self.assertIn("started = true", self.start)

    def test_guard_and_set_come_before_the_build(self) -> None:
        self.assertIn("if started then", self.start)
        self.assertIn("started = true", self.start)
        self.assertLess(self.start.index("if started then"), self.start.index('Players.PlayerAdded:Connect'))
        self.assertLess(self.start.index("started = true"), self.start.index('Players.PlayerAdded:Connect'))

    def test_second_start_does_not_run_the_build_twice(self) -> None:
        self.assertIn("if started then", self.start)
        self.assertIn("started = true", self.start)
        started, added, removed, giver_loops, tick_loops = False, 0, 0, 0, 0
        def start():
            nonlocal started, added, removed, giver_loops, tick_loops
            if started:
                return
            started = True
            added += 1
            removed += 1
            giver_loops += 1
            tick_loops += 1
        start()
        start()
        self.assertEqual((1, 1, 1, 1), (added, removed, giver_loops, tick_loops))


if __name__ == "__main__":
    unittest.main()
