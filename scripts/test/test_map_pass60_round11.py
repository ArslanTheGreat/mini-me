"""Map audit pass 60 round 11: Missing SoundAsset cue id skips quietly (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP60 = ROOT / "captures/map-audit-pass60"


class MapPass60Round11(unittest.TestCase):
    def test_fix(self):
        s = WL.read_text(encoding="utf-8")
        self.assertIn("local warnedCues", s)
        self.assertIn("if not warnedCues[species.cue] then", s)
        self.assertIn("warnedCues[species.cue] = true", s)
        self.assertIn('type(cue.id) == "string" and cue.id ~= ""', s)


if __name__ == "__main__":
    unittest.main()
