"""Pass 51 round 20: style guard, byte-identical copies and new locked constants stay intact."""
from __future__ import annotations
import sys, re, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_style_and_locked_constants(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        mirror(self, COMP, MAP_COMP)
        for token in (
            'CardArt.LOCKED_NAME = "? ? ?"',
            'CardArt.LOCKED_ABILITY = "? ? ?"',
            'CardArt.LOCKED_STATS = "LOCKED"',
            'CardArt.LOCKED_TITLE = "CARD - NOT MET"',
            "CardArt.LOCKED_PAGE =",
        ):
            self.assertIn(token, art, token)
        self.assertEqual(art.count("TextScaled = true"), 1)
        for body in (art, client, read(COMP)):
            for banned in ("rainbow", "halo", "glow", "TweenService", "TweenInfo"):
                self.assertNotIn(banned.lower(), body.lower())
            self.assertNotIn('Instance.new("UITextSizeConstraint")', body)
            for font in re.findall(r"Enum\.Font\.(\w+)", body):
                self.assertTrue(font.startswith("BuilderSans"), font)
        self.assertNotIn("Color3.fromRGB(186, 146, 84)", art + client + read(COMP))
        self.assertIn("CardArt.ART = {", art)


if __name__ == "__main__":
    unittest.main(verbosity=2)
