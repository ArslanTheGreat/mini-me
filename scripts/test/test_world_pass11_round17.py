"""World pass 11 round 17: QualityClient setLow accepts only the boolean true for LOW.

Fresh fault: setLow compared low == on and branched on any truthy value, so setLow(1) or
setLow("low") enabled LOW, and setLow(nil) while low was false enabled HIGH instead of no-op.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "QualityClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "QualityClient.luau"


class T(unittest.TestCase):
    def test_set_low_normalizes_on_to_boolean(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function setLow(on)"):s.index("UserInputService.InputBegan:Connect")]
            self.assertIn("on = on == true", block, str(p))
            self.assertIn("if low == on then", block, str(p))
            self.assertLess(block.index("on = on == true"), block.index("if low == on then"), str(p))
            self.assertLess(block.index("on = on == true"), block.index("if on then"), str(p))
            self.assertIn("setLow(not low)", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
