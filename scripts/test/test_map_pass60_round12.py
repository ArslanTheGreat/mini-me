"""Map audit pass 60 round 12: Missing SoundAsset cue proof at most one warning (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP60 = ROOT / "captures/map-audit-pass60"


class MapPass60Round12(unittest.TestCase):
    def test_fix(self):
        s = (CAP60 / "wildlife-audio-proof.log").read_text(encoding="utf-8")
        self.assertIn("MISSING CUE SKIPPED OK", s)
        self.assertIn("warnings=1", s)
        self.assertIn("missingCueSkipped=1", s)


if __name__ == "__main__":
    unittest.main()
