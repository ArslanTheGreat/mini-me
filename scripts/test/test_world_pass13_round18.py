"""World pass 13 round 18: DayCycle.preset checks the hour type before tonumber.

Fresh fault: preset(hour) called tonumber(hour) directly, so a table or boolean hour could error
before the non-finite fallback to 0 ran.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DayCycle.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "DayCycle.luau"


class T(unittest.TestCase):
    def test_preset_guards_hour_type(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function DayCycle.preset(hour)"):s.index("local a, b, t")]
            guard = 'if type(hour) ~= "number" and type(hour) ~= "string" then\n\t\thour = 0\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertIn("local h = tonumber(hour) or 0", block, str(p))
            self.assertLess(block.index(guard), block.index("local h = tonumber(hour) or 0"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
