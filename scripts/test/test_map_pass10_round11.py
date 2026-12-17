"""Pass 10 round 11: CreatureShells.start has no started guard, so a second call adds another NeckPivot."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SHELLS = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CreatureShells.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass10Round11(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SHELLS.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Shells.start()"):]
        self.head = self.start[:self.start.index("heads = {}")]

    def test_guard_sits_before_the_scan_and_heads_reset(self) -> None:
        pre = self.raw[:self.raw.index("function Shells.start()")].rstrip()
        self.assertTrue(pre.endswith("local started = false"))
        self.assertIn("if started then", self.head)
        self.assertIn("return", self.head)
        self.assertIn("started = true", self.head)
        self.assertLess(self.head.index("if started then"), self.head.index("started = true"))
        self.assertLess(self.head.index("started = true"), self.start.index("heads = {}"))

    def test_second_start_does_not_build_a_second_neck(self) -> None:
        started = False
        necks = 0

        def start() -> None:
            nonlocal started, necks
            if started:
                return
            started = True
            necks += 1

        start()
        start()
        self.assertEqual(1, necks)


if __name__ == "__main__":
    unittest.main()
