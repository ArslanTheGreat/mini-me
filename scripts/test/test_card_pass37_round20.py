"""Pass 37 round 20: Edge mount base cap right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass37_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Edge mount base cap right', 'Edge mount base cap right', 'edgeMountBase.Parent = edgeMount', 'local edgeMountFoot = Instance.new("Frame")')

    def test_pass37_guard(self) -> None:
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
        self.assertEqual(cards_body.count("Color3.fromRGB(186, 146, 84)"), 0)
        self.assertEqual(comp_body.count("local cardsOn = true"), 1)
        self.assertGreaterEqual(comp_body.count("cardsOn = not cardsOn"), 1)
        for body in (art_body, cards_body, comp_body):
            self.assertIn("Color3.fromRGB(186, 176, 158)", body)
        self.assertIn("Color3.fromRGB(23, 19, 16)", cards_body)
        self.assertIn("Color3.fromRGB(23, 19, 16)", comp_body)
        all_body = art_body + cards_body + comp_body
        for token in ['Title lip cap left', 'Title lip cap right', 'Title accent cap left', 'Title accent cap right', 'Title rule cap left', 'Title rule cap right', 'Title base cap left', 'Title base cap right', 'Title edge cap top', 'Title edge cap bottom', 'Bond band end left', 'Bond band end right', 'Art top cap left', 'Art top cap right', 'Art floor end left', 'Art floor end right', 'Mount base cap left', 'Mount base cap right', 'Edge mount base cap left', 'Edge mount base cap right']:
            self.assertIn(token, all_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass37_round{n:02d}.py").exists(), n)
        self.assertTrue((TESTS / "card_pass37_pin.py").exists())



if __name__ == "__main__":
    unittest.main(verbosity=2)
