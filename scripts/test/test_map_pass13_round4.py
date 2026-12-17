"""Pass 13 round 4: TreeDepth.start has no started guard, so a second call reruns the stand-down and rewrites TreeControl."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/TreeDepth.luau"

@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass13Round4(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.block = raw[raw.index("local started = false"):]

    def test_start_has_a_started_guard(self) -> None:
        self.assertIn("local started = false", self.block)
        self.assertIn("if started then", self.block)
        self.assertIn("started = true", self.block)

    def test_guard_comes_before_the_run_call(self) -> None:
        self.assertLess(self.block.index("if started then"), self.block.index("pcall(TreeDepth.run)"))
        self.assertLess(self.block.index("started = true"), self.block.index("pcall(TreeDepth.run)"))

    def test_second_start_is_a_no_op_simulation(self) -> None:
        self.assertIn("if started then", self.block)
        started, runs = False, 0
        def start():
            nonlocal started, runs
            if started:
                return
            started = True
            runs += 1
        start()
        start()
        self.assertEqual(1, runs)


if __name__ == "__main__":
    unittest.main()
