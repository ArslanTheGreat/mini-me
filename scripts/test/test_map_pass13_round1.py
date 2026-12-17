"""Pass 13 round 1: TownDresser.start sets started before the TownFolk folder check, so a first call without TownFolk blocks every later retry."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/TownDresser.luau"

@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass13Round1(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.start = raw[raw.index("function Dresser.start()"):]
        self.start = self.start[:self.start.index("\nend\n") + 5]

    def test_guard_returns_when_started(self) -> None:
        self.assertIn("if started then", self.start)
        self.assertIn("started = true", self.start)
        self.assertLess(self.start.index("if started then"), self.start.index("if not folder then"))

    def test_started_is_set_after_folder_check(self) -> None:
        self.assertLess(self.start.index("if not folder then"), self.start.index("started = true"))
        self.assertLess(self.start.index("started = true"), self.start.index("local people = 0"))

    def test_missing_folder_then_retry_dresses_once(self) -> None:
        self.assertLess(self.start.index("if not folder then"), self.start.index("started = true"))
        started, calls = False, 0
        def start(has_folder):
            nonlocal started, calls
            if started:
                return
            if not has_folder:
                return
            started = True
            calls += 1
        start(False)
        start(True)
        start(True)
        self.assertEqual((1, True), (calls, started))


if __name__ == "__main__":
    unittest.main()
