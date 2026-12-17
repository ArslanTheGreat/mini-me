"""Pass 12 round 2: GreatTreeRoute.start has no started guard and never resets its part counter."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/GreatTreeRoute.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round2(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.cut = self.raw.index("function Route.start(")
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
        self.assertLess(self.start.index("if started then"), self.start.index('workspace:FindFirstChild("HG_TreeRoute")'))
        self.assertLess(self.start.index("started = true"), self.start.index('workspace:FindFirstChild("HG_TreeRoute")'))
        self.assertIn("count = 0", self.start)
        self.assertLess(self.start.index("count = 0"), self.start.index('workspace:FindFirstChild("HG_TreeRoute")'))

    def test_second_start_does_not_run_the_build_twice(self) -> None:
        self.assertIn("if started then", self.start)
        self.assertIn("started = true", self.start)
        count, started, builds, last = 0, False, 0, 0
        def start(parts):
            nonlocal count, started, builds, last
            if started:
                return last
            started = True
            count = 0
            builds += 1
            count += parts
            last = count
            return last
        self.assertEqual(15, start(15))
        self.assertEqual(15, start(15))
        self.assertEqual((1, 15), (builds, count))


if __name__ == "__main__":
    unittest.main()
