"""World pass 12 round 6: DayCycle.apply requires boolean true for HG_DarkZone.

Fresh fault: apply() stopped the surface clock on any truthy HG_DarkZone attribute, so a saved
string or number attribute froze the surface light for everyone.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DayCycle.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "DayCycle.luau"


class T(unittest.TestCase):
    def test_apply_dark_zone_requires_boolean_true(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function DayCycle.apply("):s.index("local sig = signatureOf(p)")]
            want = 'if workspace:GetAttribute("HG_DarkZone") == true then'
            self.assertIn(want, block, str(p))
            self.assertNotIn('if workspace:GetAttribute("HG_DarkZone") then', block, str(p))
            self.assertLess(block.index(want), block.index("local p = DayCycle.preset(hour)"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
