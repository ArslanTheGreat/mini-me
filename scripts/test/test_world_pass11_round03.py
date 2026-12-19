"""World pass 11 round 3: PhotoModeClient _G.HG_PHOTO accepts only true and false booleans.

Fresh fault: the command used Lua truthiness, so a string, number or table switched photo mode
just because it was truthy or falsey instead of only the booleans true and false.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PhotoModeClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "PhotoModeClient.luau"


class T(unittest.TestCase):
    def test_photo_command_uses_strict_boolean_checks(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            cmd = s[s.index("_G.HG_PHOTO = function(v)"):]
            self.assertIn("elseif v == true and not on then", cmd, str(p))
            self.assertIn("elseif v == false and on then", cmd, str(p))
            self.assertNotIn("elseif v and not on then", cmd, str(p))
            self.assertNotIn("elseif (not v) and on then", cmd, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
