"""Pass 63 round 20: BETA/map mirrors, style rules and the complete audit report stay intact."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import *

class T(unittest.TestCase):
    def test_mirrors_style_and_report(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        mirror(self, ROSTER, MAP_ROSTER)
        mirror(self, CARD_IDS, MAP_CARD_IDS)
        mirror(self, SERVER, MAP_SERVER)
        self.assertEqual(art.count("TextScaled = true"), 1)
        for banned in ("rainbow", "halo", "glow", "TweenService", "TweenInfo"):
            self.assertNotIn(banned.lower(), art.lower())
        self.assertNotIn('Instance.new("UITextSizeConstraint")', art)
        for font in re.findall(r"Enum\.Font\.(\w+)", art):
            self.assertTrue(font.startswith("BuilderSans"), font)
        doc = report_text(self)
        for token in ("Card audit pass 63", "TEST ONLY", "0 Studio Play frames", "### Missing art files (43)"):
            self.assertIn(token, doc)
        self.assertEqual(len(report_missing(doc)), 43)
        self.assertEqual(len(roster_rows()), 43)

if __name__ == "__main__":
    unittest.main(verbosity=2)
