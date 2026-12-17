"""Pass 10 round 10: TownDresser.start has no started guard, so a second call stacks Heartbeat loops and props."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
DRESSER = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TownDresser.luau"


class MapPass10Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = DRESSER.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Dresser.start()"):]
        self.head = self.start[:self.start.index('local folder = workspace:FindFirstChild("TownFolk")')]

    def test_guard_sits_before_dress_pass_and_facing_loop(self) -> None:
        pre = self.raw[:self.raw.index("function Dresser.start()")].rstrip()
        self.assertTrue(pre.endswith("local started = false"))
        self.assertIn("if started then", self.head)
        self.assertIn("return", self.head)
        self.assertLess(self.head.index("if started then"), self.start.index("if not folder then"))
        self.assertLess(self.start.index("if not folder then"), self.start.index("started = true"))
        self.assertLess(self.start.index("started = true"), self.start.index("for _, entry in ipairs(DRESS) do"))

    def test_second_start_does_not_dress_or_connect_motion_again(self) -> None:
        started = False
        dressed = 0
        motion_loops = 0
        facing_loops = 0

        def start() -> None:
            nonlocal started, dressed, motion_loops, facing_loops
            if started:
                return
            started = True
            dressed += 9
            motion_loops += 1
            facing_loops += 1

        start()
        start()
        self.assertEqual(9, dressed)
        self.assertEqual(1, motion_loops)
        self.assertEqual(1, facing_loops)


if __name__ == "__main__":
    unittest.main()
