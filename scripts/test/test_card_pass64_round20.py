"""Pass 64 mirrors, style rules, report and outside-lane notes stay intact."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

ROSTER_ART_PATHS = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in roster_rows()}

class T(unittest.TestCase):
    def test_mirrors_style_report(self) -> None:
        art = read(ART)
        doc = report_text(self)
        mirror(self, ART, MAP_ART)
        mirror(self, ROSTER, MAP_ROSTER)
        mirror(self, SERVER, MAP_SERVER)
        mirror(self, CARD_IDS, MAP_CARD_IDS)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertEqual(art.count("TextScaled = true"), 1)
        for banned in ("rainbow", "halo", "glow", "TweenService", "TweenInfo"):
            self.assertNotIn(banned.lower(), art.lower())
        self.assertNotIn('Instance.new("UITextSizeConstraint")', art)
        self.assertEqual(len(report_girls(doc)), 43)
        self.assertEqual(len(report_missing(doc)), 43)
        for token in ("Card audit pass 64", "TEST ONLY", "0 Studio Play frames", "### Missing art files (43)",
                      "Save.hydrate", "HG_TalkOpen", "16 against server 14"):
            self.assertIn(token, doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
