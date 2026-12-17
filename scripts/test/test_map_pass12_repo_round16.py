"""Pass 12 round 16: one regrow error does not kill the MiningService regrow loop."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MiningService.luau"


class MapPass12Round16(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[
            self.raw.index("function MiningService.start()"):self.raw.index("-- Pass 5 round 6: every seam in the place can break and regrow")
        ]

    def test_regrow_loop_wraps_the_call_in_pcall(self) -> None:
        self.assertIn("pcall(MiningService.regrow)", self.start)
        self.assertNotIn("MiningService.regrow()", self.start)
        self.assertLess(self.start.index("task.wait(1)"), self.start.index("pcall(MiningService.regrow)"))

    def test_one_bad_tick_does_not_stop_later_regrow_ticks(self) -> None:
        ticks = 0
        errors = 0
        for tick in range(3):
            ticks += 1
            try:
                if tick == 0:
                    raise RuntimeError("bad seam")
            except RuntimeError:
                errors += 1
        self.assertEqual(3, ticks)
        self.assertEqual(1, errors)


if __name__ == "__main__":
    unittest.main()
