"""Map audit pass 58 round 16: wildlife timed cue does not restart a playing cue and stops at idle zone (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"


class MapPass58Round16(unittest.TestCase):
    def test_fix(self):
        s = WL.read_text(encoding="utf-8")
        self.assertIn("if state.sound then\n\t\t\tif not inZone then", s)
        block = s[s.index("if not inZone then"):s.index("else", s.index("if not inZone then"))]
        self.assertIn("state.sound:Stop()", block)
        timed = s[s.index("if now >= state.cueAt then"):s.index("if state.label then", s.index("if now >= state.cueAt then"))]
        self.assertLess(timed.index("if not state.sound.IsPlaying then"), timed.index("state.sound:Play()"))


if __name__ == "__main__":
    unittest.main()
