"""Map audit pass 31 round 8: FindTruth.report calls mod.finds on a bad label or module (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round8(unittest.TestCase):
    def test_report_guard(self) -> None:
        raw = (SRC / "FindTruth.luau").read_text(encoding="utf-8")
        block = raw[raw.index('local function report('):raw.index('function Truth.start()')]
        self.assertIn('if type(label) ~= "string" or type(mod) ~= "table" or type(mod.finds) ~= "function" then', block)
        self.assertLess(block.index('if type(label) ~= "string" or type(mod) ~= "table" or type(mod.finds) ~= "function" then'), block.index('local finds = mod.finds()'), block)
        self.assertIn('return 0', block)
        self.assertLess(block.index('return 0'), block.index('local finds = mod.finds()'), block)


if __name__ == "__main__":
    unittest.main()
