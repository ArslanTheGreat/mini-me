"""World pass 11 round 19: WorldPaint Paint.start is idempotent and runs once.

Fresh fault: Paint.start had no started flag, so a second call reset its counters and repainted,
swept and audited the whole world again.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "WorldPaint.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "WorldPaint.luau"


class T(unittest.TestCase):
    def test_paint_start_runs_once(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local started = false", s, str(p))
            block = s[s.index("function Paint.start()"):]
            guard = "if started then\n\t\treturn\n\tend"
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('if workspace:GetAttribute("HG_PaintOff") == true then'), str(p))
            self.assertIn("started = true", block, str(p))
            self.assertGreater(block.index("started = true"), block.index("local plain = Paint.audit()"), str(p))
            self.assertLess(block.index("started = true"), block.index("return Paint"))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
