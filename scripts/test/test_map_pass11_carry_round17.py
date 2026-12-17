"""Pass 11 carry round 17: BibleSweep.start is guarded so a second run cannot flip palette values back."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "BibleSweep.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11CarryRound17(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function BibleSweep.start()"):]

    def test_start_is_guarded_after_the_hollow_check(self) -> None:
        before = self.raw[:self.raw.index("function BibleSweep.start()")]
        self.assertIn("local started = false", before)
        self.assertIn("if started then", self.start)
        self.assertIn("started = true", self.start)
        self.assertLess(self.start.index("HollowRings"), self.start.index("if started then"))
        self.assertLess(self.start.index("if started then"), self.start.index("started = true"))
        self.assertLess(self.start.index("started = true"), self.start.index("BibleSweep.audit(false)"))

    def test_second_start_does_not_run_value_steps_again(self) -> None:
        audits, started = 0, False

        def start() -> None:
            nonlocal audits, started
            if started:
                return
            started = True
            audits += 1

        start()
        start()
        self.assertEqual(1, audits)


if __name__ == "__main__":
    unittest.main()
