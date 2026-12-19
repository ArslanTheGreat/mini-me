"""World pass 12 round 20: Claim.simulateReturn rejects non-finite or negative hours.

Fresh fault: simulateReturn passed hours straight to math.min, so a NaN flipped the pending
amount to NaN and an infinite or negative value broke the offline crew cap.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Claim.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "Claim.luau"


class T(unittest.TestCase):
    def test_simulate_return_guards_hours(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function Claim.simulateReturn("):s.index("local capped = math.min(")]
            guard = 'if type(hours) ~= "number" or hours ~= hours or hours == math.huge or hours == -math.huge or hours < 0 then'
            self.assertIn(guard, block, str(p))
            self.assertIn('return "bad hours"', block, str(p))
            self.assertLess(block.index(guard), block.index('return "bad hours"'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
