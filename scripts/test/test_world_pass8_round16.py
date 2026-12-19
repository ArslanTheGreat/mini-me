"""World pass 8 round 16: SeamRush.publish must sanitize a non-finite left before math.floor and Rush_Left."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "SeamRush.luau"


class T(unittest.TestCase):
    def test_publish_guards_left(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function publish("):s.index("local function publishCarry(")]
            self.assertIn("local shownLeft = left", block, str(p))
            self.assertIn('if type(shownLeft) ~= "number" or shownLeft ~= shownLeft or shownLeft == math.huge or shownLeft == -math.huge then', block, str(p))
            self.assertIn("shownLeft = 0", block, str(p))
            self.assertIn('player:SetAttribute("Rush_Left", math.max(0, math.floor(shownLeft)))', block, str(p))
            self.assertNotIn('player:SetAttribute("Rush_Left", math.max(0, math.floor(left)))', block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
