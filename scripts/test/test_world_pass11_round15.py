"""World pass 11 round 15: MoodLight.capLight sends negative infinity to 0 with NaN.

Fresh fault: only NaN was sent to 0 and positive infinity to the cap, so a light with
Brightness or Range at -math.huge kept the negative infinite value.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MoodLight.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "MoodLight.luau"


class T(unittest.TestCase):
    def test_cap_light_sends_negative_infinity_to_zero(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function MoodLight.capLight("):s.index("local function skipped(")]
            self.assertIn("if b ~= b or b == -math.huge or b < 0 then", block, str(p))
            self.assertIn("if r ~= r or r == -math.huge or r < 0 then", block, str(p))
            self.assertLess(block.index("b == -math.huge"), block.index("elseif b > MoodLight.MAX_BRIGHTNESS"), str(p))
            self.assertLess(block.index("r == -math.huge"), block.index("elseif r > MoodLight.MAX_RANGE"), str(p))
            self.assertIn("light.Brightness = 0", block, str(p))
            self.assertIn("light.Range = 0", block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
