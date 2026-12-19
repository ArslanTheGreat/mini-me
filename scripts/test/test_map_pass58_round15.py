"""Map audit pass 58 round 15: wildlife startle cue is inside the in-zone branch only (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"


class MapPass58Round15(unittest.TestCase):
    def test_fix(self):
        s = WL.read_text(encoding="utf-8")
        idx = s.index("if distance <= WildlifeData.startle_radius(species)")
        inzone_idx = s.index("if not inZone then")
        else_idx = s.index("else", inzone_idx)
        self.assertGreater(idx, else_idx)
        startle = s[idx:s.index("if now >= state.cueAt then", idx)]
        self.assertIn("state.sound:Play()", startle)
        self.assertIn("state.cueAt = now + species.cueInterval", startle)


if __name__ == "__main__":
    unittest.main()
