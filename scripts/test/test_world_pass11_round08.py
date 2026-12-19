"""World pass 11 round 8: SeamRush.paid rejects a missing or non-instance seam.

Fresh fault: paid indexed seam with GetAttribute before any type check, so a nil, string or table
seam errored instead of returning.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "SeamRush.luau"


class T(unittest.TestCase):
    def test_paid_guards_seam_instance(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function SeamRush.paid("):s.index("function SeamRush.openNow(")]
            guard = 'if not seam or typeof(seam) ~= "Instance" then\n\t\treturn\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('seam:GetAttribute("Rush")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
