"""World pass 13 round 6: MoodLight requires boolean true for HG_MoodOff.

Fresh fault: start() and refresh() treated any truthy HG_MoodOff attribute as off, so a saved
string or number stopped the mood pass.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MoodLight.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "MoodLight.luau"


class T(unittest.TestCase):
    def test_mood_off_requires_boolean_true(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            start = s[s.index("function MoodLight.start()"):s.index("-- A second pass")]
            refresh = s[s.index("function MoodLight.refresh()"):]
            want = 'if workspace:GetAttribute(MoodLight.OFF_ATTRIBUTE) == true then'
            old = "if workspace:GetAttribute(MoodLight.OFF_ATTRIBUTE) then"
            self.assertIn(want, start, str(p))
            self.assertIn(want, refresh, str(p))
            self.assertNotIn(old, start, str(p))
            self.assertNotIn(old, refresh, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
