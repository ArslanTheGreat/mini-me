"""World pass 12 round 7: MoodLight.capLight clamps negative Brightness and Range to zero.

Fresh fault: capLight sent NaN and negative infinity to 0 but let an ordinary negative Brightness
or Range through, leaving a light in a negative state.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MoodLight.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "MoodLight.luau"


class T(unittest.TestCase):
    def test_cap_light_clamps_negative_brightness_and_range(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function MoodLight.capLight("):s.index("local function skipped(")]
            self.assertIn('if b ~= b or b == -math.huge or b < 0 then', block, str(p))
            self.assertIn('if r ~= r or r == -math.huge or r < 0 then', block, str(p))
            self.assertLess(block.index("b < 0"), block.index("light.Brightness = 0"), str(p))
            self.assertLess(block.index("r < 0"), block.index("light.Range = 0"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
