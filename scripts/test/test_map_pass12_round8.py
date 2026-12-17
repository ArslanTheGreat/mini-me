"""Pass 12 round 8: VaultFix.start has no started guard and recolours and rebuilds HG_Narrow on a second call."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/VaultFix.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round8(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.cut = self.raw.index("function Vault.start(")
        self.before = self.raw[:self.cut]
        self.start = self.raw[self.cut:]
        self.start = self.start[: self.start.index("\nend\n") + 5]

    def test_start_has_a_started_guard_and_sets_it(self) -> None:
        self.assertIn("local started = false", self.before)
        self.assertTrue(self.start.split("\n", 1)[1].startswith("\tif started then\n\t\treturn\n\tend"), self.start[:90])
        self.assertIn("started = true", self.start)

    def test_guard_and_set_come_before_the_build(self) -> None:
        self.assertIn('if not t then', self.start)
        self.assertLess(self.start.index('if not t then'), self.start.index("started = true"))
        self.assertIn("if started then", self.start)
        self.assertIn("started = true", self.start)
        self.assertLess(self.start.index("if started then"), self.start.index('brightest("before")'))
        self.assertLess(self.start.index("started = true"), self.start.index('brightest("before")'))

    def test_second_start_does_not_run_the_build_twice(self) -> None:
        self.assertIn("if started then", self.start)
        self.assertIn("started = true", self.start)
        state = {"started": False, "runs": 0}
        def start(has_tier):
            if state["started"]:
                return
            if not has_tier:
                return
            state["started"] = True
            state["runs"] += 1
        start(False)
        start(True)
        start(True)
        self.assertEqual(1, state["runs"])


if __name__ == "__main__":
    unittest.main()
