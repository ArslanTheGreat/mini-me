"""Pass 65 mirrors, style rules, report and outside-lane notes stay intact."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import *

class T(unittest.TestCase):
    def test_mirrors_style_report(self) -> None:
        doc = report_text(self)
        for a, b in ((ART, MAP_ART), (ROSTER, MAP_ROSTER), (SERVER, MAP_SERVER), (CLIENT, MAP_CLIENT), (TRUTH, MAP_TRUTH)):
            mirror(self, a, b)
        client = read(CLIENT)
        art = read(ART)
        self.assertEqual(art.count("TextScaled = true"), 1)
        for banned in ("rainbow", "halo", "glow", "TweenService", "TweenInfo"):
            self.assertNotIn(banned.lower(), art.lower())
        for font in re.findall(r"Enum\.Font\.(\w+)", client):
            self.assertTrue(font.startswith("BuilderSans"), font)
        self.assertEqual(len(report_spots(doc)), 29)
        self.assertEqual(len(report_pairs(doc)), 59)
        self.assertEqual(len(report_girls(doc)), 43)
        for token in ("Card audit pass 65", "TEST ONLY", "0 Studio Play frames", "Save.hydrate", "HG_TalkOpen", "16 against server 14"):
            self.assertIn(token, doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
