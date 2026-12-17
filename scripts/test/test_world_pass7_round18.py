"""World pass 7 round 18: MoodLight.refresh must honor HG_MoodOff instead of bypassing the off switch."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MoodLight.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "MoodLight.luau"

class T(unittest.TestCase):
    def test_refresh_respects_off_attribute(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function MoodLight.refresh()"):]
            block = block[:block.index("return MoodLight\nend") if "return MoodLight\nend" in block else block.index("return MoodLight")]
            self.assertIn("if workspace:GetAttribute(MoodLight.OFF_ATTRIBUTE) then", block, str(p))
            self.assertIn('print("[MoodLight] refresh off: HG_MoodOff is set")', block, str(p))
            self.assertIn("return { parts = 0, neon = 0, shiny = 0, lights = 0, errors = 0 }", block, str(p))
            self.assertIn("return MoodLight.scan()", block, str(p))
            self.assertLess(block.index("if workspace:GetAttribute(MoodLight.OFF_ATTRIBUTE) then"), block.index("return MoodLight.scan()"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
