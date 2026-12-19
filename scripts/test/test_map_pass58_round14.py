"""Map audit pass 58 round 14: wildlife resets cueAt outside zone and plays timed cues once inside (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"


class MapPass58Round14(unittest.TestCase):
    def test_fix(self):
        s = WL.read_text(encoding="utf-8")
        block = s[s.index("if not inZone then"):s.index("else", s.index("if not inZone then"))]
        self.assertIn("state.cueAt = now + species.cueInterval", block)
        timed = s[s.index("if now >= state.cueAt then"):s.index("if state.label then", s.index("if now >= state.cueAt then"))]
        self.assertIn("if not state.sound.IsPlaying then", timed)
        self.assertIn("state.sound:Play()", timed)
        self.assertIn("state.cueAt = now + species.cueInterval", timed)


if __name__ == "__main__":
    unittest.main()
