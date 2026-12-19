"""World pass 9 round 17: CloseButton make normalizes a non-finite y to INSET."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CloseButton.luau"
M = ROOT / "projects" / "hidden-gems" / "Shared" / "CloseButton.luau"


class T(unittest.TestCase):
    def test_close_button_guards_y_before_placing(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if type(y) ~= "number" or y ~= y or math.abs(y) == math.huge then', s, str(p))
            self.assertIn("y = CloseButton.INSET", s, str(p))
            self.assertLess(s.index('if type(y) ~= "number"'), s.index("b.Position = UDim2.new(1, -(CloseButton.INSET + CloseButton.W), 0, y or CloseButton.INSET)"), str(p))
            self.assertIn("b.Position = UDim2.new(1, -(CloseButton.INSET + CloseButton.W), 0, y or CloseButton.INSET)", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
