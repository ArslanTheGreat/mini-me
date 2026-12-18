"""World pass 13 round 12: SeamRush.paid sanitizes the SeamTier attribute type.

Fresh fault: paid read seam:GetAttribute("SeamTier") or "timber" with no type check, so a
non-string tier attribute was used as a lookup key and a heavy-core tier name.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "SeamRush.luau"


class T(unittest.TestCase):
    def test_paid_guards_tier_attribute_type(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function SeamRush.paid("):s.index("function SeamRush.openNow(")]
            self.assertIn('local rawTier = seam:GetAttribute("SeamTier")', block, str(p))
            guard = 'local tierId = if type(rawTier) == "string" and SeamRush.NAMES[rawTier] then rawTier else "timber"'
            self.assertIn(guard, block, str(p))
            self.assertNotIn('local tierId = seam:GetAttribute("SeamTier") or "timber"', block, str(p))
            self.assertLess(block.index("local rawTier ="), block.index("local pay = SeamRush.PAY[tierId]"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
