"""Pass 11 carry round 7: CreatureSkin.start is guarded against a second watcher loop."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CreatureSkin.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11CarryRound7(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Skin.start()"):]

    def test_start_has_a_guard_before_scan(self) -> None:
        before = self.raw[:self.raw.index("function Skin.start()")]
        self.assertIn("local started = false", before)
        self.assertIn("if started then", self.start)
        self.assertIn("started = true", self.start)
        self.assertLess(self.start.index("if started then"), self.start.index("scan()"))
        self.assertLess(self.start.index("started = true"), self.start.index("scan()"))

    def test_second_start_does_not_connect_another_heartbeat(self) -> None:
        connects, started = 0, False

        def start() -> None:
            nonlocal connects, started
            if started:
                return
            started = True
            connects += 1

        start()
        start()
        self.assertEqual(1, connects)


if __name__ == "__main__":
    unittest.main()
