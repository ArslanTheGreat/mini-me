"""Pass 49 round 20: card style guard, mirror copies and one TextScaled stay intact."""
from __future__ import annotations
import sys, re, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, read, mirror, line_size


class T(unittest.TestCase):
    def test_style_and_mirrors(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        comp = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertEqual(line_size(art), 14)
        self.assertEqual(art.count("TextScaled = true"), 1)
        for body in (art, client, comp):
            for banned in ("rainbow", "halo", "glow", "TweenService", "TweenInfo"):
                self.assertNotIn(banned.lower(), body.lower())
            self.assertNotIn('Instance.new("UITextSizeConstraint")', body)
            for font in re.findall(r"Enum\.Font\.(\w+)", body):
                self.assertTrue(font.startswith("BuilderSans"), font)
        self.assertNotIn("Color3.fromRGB(186, 146, 84)", art + client + comp)
        self.assertNotIn("{ CardArt.LINE_SIZE, 11, 10 }", art)
        self.assertIn("CardArt.ART = {", art)
        self.assertIn("CardArt.heroNameSize = getHeroNameSize", art)


if __name__ == "__main__":
    unittest.main(verbosity=2)
