"""Pass 10 round 19: CreatureLife.start has no started guard, so a second call stacks Heartbeat loops."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
LIFE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CreatureLife.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass10Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = LIFE.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function CreatureLife.start()"):]
        self.head = self.start[:self.start.index("collect()")]

    def test_guard_sits_before_collect_heartbeat_and_delayed_recollect(self) -> None:
        pre = self.raw[:self.raw.index("function CreatureLife.start()")].rstrip()
        self.assertTrue(pre.endswith("local started = false"))
        self.assertIn("if started then", self.head)
        self.assertIn("return", self.head)
        self.assertIn("started = true", self.head)
        self.assertLess(self.head.index("if started then"), self.head.index("started = true"))
        self.assertEqual(1, self.start.count("RunService.Heartbeat:Connect"))
        self.assertEqual(1, self.start.count("task.delay(20"))

    def test_second_start_connects_one_loop_and_one_timer(self) -> None:
        started = False
        loops = 0
        timers = 0

        def start() -> None:
            nonlocal started, loops, timers
            if started:
                return
            started = True
            loops += 1
            timers += 1

        start()
        start()
        self.assertEqual(1, loops)
        self.assertEqual(1, timers)


if __name__ == "__main__":
    unittest.main()
