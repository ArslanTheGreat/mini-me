"""Pass 67 mirrors and style rules stay intact."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import *

class T(unittest.TestCase):
    def test_mirrors_style(self) -> None:
        report_text(self)
        for a, b in ((ART, MAP_ART), (ROSTER, MAP_ROSTER), (SERVER, MAP_SERVER), (CLIENT, MAP_CLIENT),
                     (TRUTH, MAP_TRUTH), (GROUND_SERVER, MAP_GROUND_SERVER)):
            mirror(self, a, b)
        art = read(ART)
        client = read(CLIENT)
        self.assertEqual(art.count("TextScaled = true"), 1)
        for banned in ("rainbow", "halo", "glow", "TweenService", "TweenInfo"):
            self.assertNotIn(banned.lower(), art.lower())
        for font in re.findall(r"Enum\.Font\.(\w+)", client):
            self.assertTrue(font.startswith("BuilderSans"), font)

if __name__ == "__main__":
    unittest.main(verbosity=2)
