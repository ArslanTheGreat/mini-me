"""Map audit pass 58 round 13: wildlife never plays a cue when no player is in its zone (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"


class MapPass58Round13(unittest.TestCase):
    def test_fix(self):
        s = WL.read_text(encoding="utf-8")
        self.assertIn("local inZone = distance <= state.range", s)
        block = s[s.index("if not inZone then"):s.index("else", s.index("if not inZone then"))]
        self.assertIn(':Stop()', block)
        self.assertNotIn(':Play()', block)
        self.assertIn("if state.sound.IsPlaying then", block)


if __name__ == "__main__":
    unittest.main()
