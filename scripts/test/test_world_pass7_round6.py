"""World pass 7 round 6: RushHud must sanitize Rush_Left before formatting the countdown."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "RushHud.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "RushHud.luau"

class T(unittest.TestCase):
    def test_left_is_finite_whole_seconds(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local function secondsLeft(", s, str(p))
            helper = s[s.index("local function secondsLeft("):]
            helper = helper[:helper.index("\nend") + 4]
            for part in ("n ~= n", "math.huge", "math.clamp(math.floor(n), 0, 86400)"):
                self.assertIn(part, helper, str(p))
            self.assertIn("local secs = secondsLeft(left)", s, str(p))
            self.assertNotIn("math.floor(left)", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
