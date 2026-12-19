"""Map audit pass 59 round 18 (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
WL = ROOT / "projects/hidden-gems/src/server/Wildlife.luau"
TD = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
CAP58 = ROOT / "captures/map-audit-pass58"
CAP59 = ROOT / "captures/map-audit-pass59"


class MapPass59Round18(unittest.TestCase):
    def test_fix(self):
        p = CAP59 / "travel-hearing.log"
        self.assertTrue(p.is_file(), str(p))
        s = p.read_text(encoding="utf-8")
        self.assertIn("PASS59 TRAVEL PER-LISTENER OK", s)
        self.assertIn("near listener hears at 0", s)
        self.assertIn("edge listener attenuated at 48", s)
        self.assertIn("far listener silent at 60", s)


if __name__ == "__main__":
    unittest.main()
