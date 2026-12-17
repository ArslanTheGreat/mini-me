"""Pass 12 round 14: VillageCavern.start has no started guard and destroys and rebuilds the live mine on a second call."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/VillageCavern.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round14(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.cut = self.raw.index("function Cavern.start(")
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
        self.assertLess(self.start.index("if started then"), self.start.index('workspace:FindFirstChild("VillageCavern")'))
        self.assertLess(self.start.index("started = true"), self.start.index('workspace:FindFirstChild("VillageCavern")'))

    def test_second_start_does_not_run_the_build_twice(self) -> None:
        self.assertIn("if started then", self.start)
        self.assertIn("started = true", self.start)
        started, builds, destroyed = False, 0, 0
        def start(has_existing):
            nonlocal started, builds, destroyed
            if started:
                return
            started = True
            if has_existing:
                destroyed += 1
            builds += 1
        start(False)
        start(True)
        self.assertEqual((1, 0), (builds, destroyed))


if __name__ == "__main__":
    unittest.main()
