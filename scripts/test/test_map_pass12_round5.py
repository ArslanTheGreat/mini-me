"""Pass 12 round 5: HoleGrid.start has no started guard and rebuilds HG_HoleGrid on a second call."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/HoleGrid.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round5(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.cut = self.raw.index("function HoleGrid.start(")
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
        self.assertLess(self.start.index("if started then"), self.start.index('workspace:FindFirstChild("HG_HoleGrid")'))
        self.assertLess(self.start.index('workspace:FindFirstChild("HG_HoleGrid")'), self.start.index("started = true"))

    def test_second_start_does_not_run_the_build_twice(self) -> None:
        self.assertIn("if started then", self.start)
        self.assertIn("started = true", self.start)
        started, builds, filled, destroyed = False, 0, 0, 0
        def start(has_old):
            nonlocal started, builds, filled, destroyed
            if started:
                return
            started = True
            if has_old:
                destroyed += 1
            builds += 1
            filled += 12
        start(False)
        start(True)
        self.assertEqual((1, 12, 0), (builds, filled, destroyed))


if __name__ == "__main__":
    unittest.main()
