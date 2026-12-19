"""Map audit pass 58 round 12: wildlife cue range reads the cue maxDistance with finite fallback (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"


class MapPass58Round12(unittest.TestCase):
    def test_fix(self):
        s = WL.read_text(encoding="utf-8")
        self.assertIn("local function cue_range(species)", s)
        fn = s[s.index("local function cue_range(species)"):s.index("local function part(")]
        self.assertIn("pcall(SoundAssets.cue, species.cue)", fn)
        self.assertIn("return 80", fn)
        self.assertIn("range = cue_range(species)", s)
        self.assertIn("range: number,", s)


if __name__ == "__main__":
    unittest.main()
