"""World pass 12 round 1: WalletLogic.held sanitizes raw wallet values.

Fresh fault: held() passed wallet[kind] straight into math.floor and then a positive test, so a
string or table value errored the HUD list and a non-finite number printed inf in the HUD.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "WalletLogic.luau"
M = ROOT / "projects" / "hidden-gems" / "Shared" / "WalletLogic.luau"


class T(unittest.TestCase):
    def test_held_requires_finite_positive_number(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function WalletLogic.held("):]
            guard = 'if type(raw) == "number" and raw == raw and raw ~= math.huge and raw ~= -math.huge and raw > 0 then'
            self.assertIn("local raw = wallet[kind]", block, str(p))
            self.assertIn(guard, block, str(p))
            self.assertIn("local amount = math.floor(raw)", block, str(p))
            self.assertNotIn("math.floor(wallet[kind] or 0)", block, str(p))
            self.assertLess(block.index(guard), block.index("math.floor(raw)"), str(p))
            self.assertLess(block.index("local raw = wallet[kind]"), block.index(guard), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
