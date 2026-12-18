"""World pass 8 round 3: QualityClient setLow must see the real ROW and paintRow locals."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "QualityClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "QualityClient.luau"


class T(unittest.TestCase):
    def test_row_and_paint_row_declared_before_set_low(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            low = s.index("local function setLow")
            self.assertLess(s.index("local ROW = nil"), low, str(p))
            self.assertLess(s.index("local paintRow"), low, str(p))
            self.assertNotIn("local ROW = nil", s[low:], str(p))
            self.assertIn("paintRow = function()", s, str(p))
            self.assertNotIn("local function paintRow()", s, str(p))
            block = s[low:s.index("UserInputService.InputBegan:Connect")]
            self.assertIn("if ROW and ROW.root and ROW.root.Visible then\n\t\tpaintRow()\n\tend", block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
