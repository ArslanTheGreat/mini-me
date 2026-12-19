"""World pass 12 round 16: WorldPaint.start requires boolean true for HG_PaintOff.

Fresh fault: Paint.start skipped the whole paint pass on any truthy HG_PaintOff attribute, so a
saved string or number attribute left the whole world unpainted.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "WorldPaint.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "WorldPaint.luau"


class T(unittest.TestCase):
    def test_paint_off_requires_boolean_true(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function Paint.start()"):]
            want = 'if workspace:GetAttribute("HG_PaintOff") == true then'
            self.assertIn(want, block, str(p))
            self.assertNotIn('if workspace:GetAttribute("HG_PaintOff") then', block, str(p))
            self.assertLess(block.index(want), block.index("runBatch(1, BATCH1)"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
