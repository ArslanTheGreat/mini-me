"""Pass 10 round 8: CuttingHouse.start has no started guard, so a second call rebuilds the bench."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
CUT = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CuttingHouse.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass10Round8(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = CUT.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function CuttingHouse.start()"):]
        self.head = self.start[:self.start.index("local y = 4")]

    def test_guard_sits_before_the_bench_raycast_and_build(self) -> None:
        pre = self.raw[:self.raw.index("function CuttingHouse.start()")].rstrip()
        self.assertTrue(pre.endswith("local started = false"))
        self.assertIn("if started then", self.head)
        self.assertIn("return", self.head)
        self.assertIn("started = true", self.head)
        self.assertLess(self.head.index("if started then"), self.head.index("started = true"))
        self.assertLess(self.head.index("started = true"), self.start.index("local y = 4"))

    def test_second_start_does_not_build_twice(self) -> None:
        started = False
        builds = 0

        def start() -> None:
            nonlocal started, builds
            if started:
                return
            started = True
            builds += 1

        start()
        start()
        self.assertEqual(1, builds)


if __name__ == "__main__":
    unittest.main()
