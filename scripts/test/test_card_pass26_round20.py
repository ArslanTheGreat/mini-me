"""Pass 26 round 20: Name size non-string guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass26_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '-- pass 26: a non-string name falls to the smallest size without measuring its text', '\t-- pass 26: a non-string name falls to the smallest size without measuring its text\n\tif type(name) ~= "string" then\n\t\treturn CardArt.NAME_MIN\n\tend', 'getNameSize = function(name: string): number', '\tlocal safe = string.gsub(tostring(name or ""), "%c+", " ")')


    def test_pass26_guard(self) -> None:
        art_body = ART.read_text(encoding="utf-8")
        cards_body = CLIENT.read_text(encoding="utf-8")
        comp_body = COMP.read_text(encoding="utf-8")
        for beta, mapped in ((ART, MAP_ART), (CLIENT, MAP_CLIENT), (COMP, MAP_COMP)):
            self.assertEqual(beta.read_text(encoding="utf-8"), mapped.read_text(encoding="utf-8"))
        for body in (art_body, cards_body, comp_body):
            for banned in ("rainbow", "halo", "glow"):
                self.assertNotIn(banned, body.lower())
            self.assertNotIn("TweenService", body)
            self.assertNotIn("TweenInfo", body)
            self.assertNotIn('Instance.new("UITextSizeConstraint")', body)
            for font in re.findall(r"Enum\.Font\.(\w+)", body):
                self.assertTrue(font.startswith("BuilderSans"), font)
        self.assertEqual(art_body.count("TextScaled = true"), 1)
        self.assertEqual(art_body.count("corner.CornerRadius = UDim.new(0, CardArt.RADIUS)"), 2)
        self.assertEqual(cards_body.count("Color3.fromRGB(186, 146, 84)"), 0)
        self.assertEqual(comp_body.count("local cardsOn = false"), 1)
        all_body = art_body + cards_body + comp_body
        for token in ['Rank badge back corner left', 'Rank badge back corner right', 'Facts plate top rail', 'Facts plate base rail', 'Bond track corner left', 'Bond track corner right', 'Page top corner left', 'Page top corner right', 'Token plate corner top left', 'Token plate corner top right', 'Token plate corner bottom left', 'Token plate corner bottom right', 'Detail side corner left', 'Detail side corner right', 'Detail foot corner left', 'Detail foot corner right', 'Detail title plate rail left', 'Detail title plate rail right', 'Reveal chip side rail left', '-- pass 26: a non-string name falls to the smallest size without measuring its text']:
            self.assertIn(token, all_body, token)
        for name in ['Rank badge back corner left', 'Rank badge back corner right', 'Facts plate top rail', 'Facts plate base rail', 'Bond track corner left', 'Bond track corner right', 'Page top corner left', 'Page top corner right', 'Token plate corner top left', 'Token plate corner top right', 'Token plate corner bottom left', 'Token plate corner bottom right', 'Detail side corner left', 'Detail side corner right', 'Detail foot corner left', 'Detail foot corner right', 'Detail title plate rail left', 'Detail title plate rail right', 'Reveal chip side rail left']:
            self.assertIn(name, all_body, name)
        for guard in ['Reveal chip side rail left', '-- pass 26: a non-string name falls to the smallest size without measuring its text']:
            self.assertIn(guard, all_body, guard)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass26_round{n:02d}.py").exists(), n)
        self.assertTrue((TESTS / "card_pass26_pin.py").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
