"""Map audit pass 31 round 8: FindTruth.start guards mod before report calls mod.finds (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round8(unittest.TestCase):
    def test_report_guard(self) -> None:
        raw = (SRC / "FindTruth.luau").read_text(encoding="utf-8")
        guard = 'if type(mod) ~= "table" or type(mod.finds) ~= "function" then'
        start = raw[raw.index('function Truth.start()'):raw.index('report("before", mod)') + len('report("before", mod)')]
        self.assertIn(guard, start)
        self.assertLess(start.index(guard), start.index('report("before", mod)'))
        self.assertIn('return', start[start.index(guard):])
        self.assertLess(start.index(guard), start.index('return', start.index(guard)))


if __name__ == "__main__":
    unittest.main()
