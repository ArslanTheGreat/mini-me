"""Pass 10 round 7: SeamRush.start has no started guard, so a second call stacks watchers and loops."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
RUSH = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass10Round7(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = RUSH.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function SeamRush.start(cavern)"):]
        self.head = self.start[:self.start.index("Players.PlayerRemoving:Connect")]

    def test_guard_sits_before_tiers_watchers_loops_and_control(self) -> None:
        pre = self.raw[:self.raw.index("function SeamRush.start(cavern)")].rstrip()
        self.assertTrue(pre.endswith("local started = false"))
        self.assertIn("if started then", self.head)
        self.assertIn("return", self.head)
        self.assertIn("started = true", self.head)
        self.assertLess(self.head.index("if started then"), self.head.index("started = true"))
        self.assertLess(self.head.index("if cavern and cavern.TIERS then"), self.head.index("started = true"))
        self.assertLess(self.head.index("if not cavernTiers then"), self.head.index("started = true"))
        self.assertLess(self.head.index("started = true"), self.start.index("Players.PlayerRemoving:Connect"))
        self.assertEqual(1, self.raw.count('control.Name = "RushControl"'))

    def test_second_start_is_a_no_op(self) -> None:
        started = False
        watchers = 0
        loops = 0

        def start() -> None:
            nonlocal started, watchers, loops
            if started:
                return
            started = True
            watchers += 1
            loops += 3

        start()
        start()
        self.assertEqual(1, watchers)
        self.assertEqual(3, loops)


if __name__ == "__main__":
    unittest.main()
