"""Pass 52 round 20: style guard, byte-identical copies and the pass 52 hint and Complete rules."""
from __future__ import annotations
import sys, re, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass52_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, read, mirror, complete_ok, detail_sentence_ok, COMPLETE_LINE


class T(unittest.TestCase):
    def test_pass52_style_and_rules(self) -> None:
        art = read(ART)
        client = read(CLIENT)
        mirror(self, ART, MAP_ART)
        mirror(self, CLIENT, MAP_CLIENT)
        for body in (art, client):
            for banned in ("rainbow", "halo", "glow", "TweenService", "TweenInfo", "UITextSizeConstraint"):
                if banned == "UITextSizeConstraint":
                    self.assertNotIn('Instance.new("UITextSizeConstraint")', body)
                else:
                    self.assertNotIn(banned.lower(), body.lower(), banned)
            self.assertNotIn("Color3.fromRGB(186, 146, 84)", body)
            for font in re.findall(r"Enum\.Font\.(\w+)", body):
                self.assertTrue(font.startswith("BuilderSans"), font)
        self.assertEqual(art.count("TextScaled = true"), 1)
        self.assertNotIn("Meet her in the mine", art)
        self.assertNotIn("LOCKED_PAGE", art)
        self.assertTrue(detail_sentence_ok(art))
        self.assertTrue(complete_ok(client))
        self.assertIn(COMPLETE_LINE, read(CLIENT))


if __name__ == "__main__":
    unittest.main(verbosity=2)
