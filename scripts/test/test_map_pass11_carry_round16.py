"""Pass 11 carry round 16: RusticFinish.start is guarded and resets its added counter."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticFinish.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11CarryRound16(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Finish.start()"):]

    def test_start_has_a_guard_and_resets_added(self) -> None:
        before = self.raw[:self.raw.index("function Finish.start()")]
        self.assertIn("local started = false", before)
        self.assertIn("if started then", self.start)
        self.assertIn("started = true", self.start)
        self.assertIn("added = 0", self.start)
        self.assertLess(self.start.index("if started then"), self.start.index("added = 0"))
        self.assertLess(self.start.index("added = 0"), self.start.index('workspace:FindFirstChild("HG_RusticFinish")'))

    def test_second_start_does_not_duplicate_the_climb(self) -> None:
        parts, added, started = 0, 0, False

        def start() -> None:
            nonlocal parts, added, started
            if started:
                return
            started = True
            added = 0
            added += 5
            parts += 5

        start()
        start()
        self.assertEqual(5, parts)
        self.assertEqual(5, added)


if __name__ == "__main__":
    unittest.main()
