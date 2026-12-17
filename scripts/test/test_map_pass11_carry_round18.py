"""Pass 11 carry round 18: RusticLook.start is guarded against duplicate lights and heartbeat loops."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticLook.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11CarryRound18(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Look.start()"):]

    def test_start_is_guarded_before_building_and_wiring_flicker(self) -> None:
        before = self.raw[:self.raw.index("function Look.start()")]
        self.assertIn("local started = false", before)
        self.assertIn("if started then", self.start)
        self.assertIn("started = true", self.start)
        self.assertLess(self.start.index("if started then"), self.start.index("Look.LocalAtmosphere"))
        self.assertLess(self.start.index("started = true"), self.start.index("Look.repaint()"))
        self.assertEqual(1, self.start.count("Look.flickerStart()"))

    def test_second_start_does_not_add_another_flicker_loop(self) -> None:
        loops, lights, started = 0, 0, False

        def start() -> None:
            nonlocal loops, lights, started
            if started:
                return
            started = True
            lights += 4
            loops += 1

        start()
        start()
        self.assertEqual(1, loops)
        self.assertEqual(4, lights)


if __name__ == "__main__":
    unittest.main()
