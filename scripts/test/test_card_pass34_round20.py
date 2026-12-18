"""Pass 34 round 20: Art foot band cap right and pass 34 guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass34_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / "scripts" / "test"


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Art foot band cap right', '\tlocal artFootBandCapRight = frame(root, "Art foot band cap right", UDim2.fromOffset(90, 85), UDim2.fromOffset(1, 4), FRAME_RIM)\n\tartFootBandCapRight.BackgroundTransparency = 0.60\n\tartFootBandCapRight.ZIndex = 4', 'local artFootBand = frame(root, "Art foot band"', 'local tokenBacking = frame(root, "Token backing"')

    def test_pass34_guard(self) -> None:
        art_body = ART.read_text(encoding="utf-8")
        cards_body = CLIENT.read_text(encoding="utf-8")
        comp_body = COMP.read_text(encoding="utf-8")
        for beta, mapped in ((ART, MAP_ART), (CLIENT, MAP_CLIENT), (COMP, MAP_COMP)):
            self.assertEqual(beta.read_text(encoding="utf-8"), mapped.read_text(encoding="utf-8"))
        for body_text in (art_body, cards_body, comp_body):
            for banned in ("rainbow", "halo", "glow"):
                self.assertNotIn(banned, body_text.lower())
            self.assertNotIn("TweenService", body_text)
            self.assertNotIn("TweenInfo", body_text)
            self.assertNotIn('Instance.new("UITextSizeConstraint")', body_text)
            for font in re.findall(r"Enum\.Font\.(\w+)", body_text):
                self.assertTrue(font.startswith("BuilderSans"), font)
        self.assertEqual(art_body.count("TextScaled = true"), 1)
        self.assertEqual(art_body.count("corner.CornerRadius = UDim.new(0, CardArt.RADIUS)"), 2)
        self.assertEqual(cards_body.count("Color3.fromRGB(186, 146, 84)"), 0)
        self.assertEqual(comp_body.count("local cardsOn = true"), 1)
        all_body = art_body + cards_body + comp_body
        self.assertIn('Title lip cap left', all_body, 'Title lip cap left')
        self.assertIn('Title lip cap right', all_body, 'Title lip cap right')
        self.assertIn('Detail mount foot cap left', all_body, 'Detail mount foot cap left')
        self.assertIn('Detail mount foot cap right', all_body, 'Detail mount foot cap right')
        self.assertIn('Reveal mount foot cap left', all_body, 'Reveal mount foot cap left')
        self.assertIn('Reveal mount foot cap right', all_body, 'Reveal mount foot cap right')
        self.assertIn('Reveal mount rail cap left', all_body, 'Reveal mount rail cap left')
        self.assertIn('Reveal mount rail cap right', all_body, 'Reveal mount rail cap right')
        self.assertIn('Reveal top band cap left', all_body, 'Reveal top band cap left')
        self.assertIn('Reveal top band cap right', all_body, 'Reveal top band cap right')
        self.assertIn('Reveal foot band cap left', all_body, 'Reveal foot band cap left')
        self.assertIn('Reveal foot band cap right', all_body, 'Reveal foot band cap right')
        self.assertIn('Reveal mount top cap left', all_body, 'Reveal mount top cap left')
        self.assertIn('Reveal mount top cap right', all_body, 'Reveal mount top cap right')
        self.assertIn('Name bar cap left', all_body, 'Name bar cap left')
        self.assertIn('Name bar cap right', all_body, 'Name bar cap right')
        self.assertIn('Art header cap left', all_body, 'Art header cap left')
        self.assertIn('Art header cap right', all_body, 'Art header cap right')
        self.assertIn('Art foot band cap left', all_body, 'Art foot band cap left')
        self.assertIn('Art foot band cap right', all_body, 'Art foot band cap right')
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass34_round{n:02d}.py").exists(), n)
        self.assertTrue((TESTS / "card_pass34_pin.py").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
