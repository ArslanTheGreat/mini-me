"""Pass 31 round 20: Back drop side rail right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass31_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, COMP, MAP_COMP, 'Back drop side rail right', '\tlocal backDropSideRight = Instance.new("Frame")\n\tbackDropSideRight.Name = "Back drop side rail right"\n\tbackDropSideRight.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackDropSideRight.Position = UDim2.fromScale(0.934, 0.5)\n\tbackDropSideRight.Size = UDim2.fromScale(0.012, 0.78)\n\tbackDropSideRight.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\n\tbackDropSideRight.BackgroundTransparency = 0.85\n\tbackDropSideRight.BorderSizePixel = 0\n\tbackDropSideRight.ZIndex = 0\n\tbackDropSideRight.Parent = backDrop', '\tbackDropSideLeft.Parent = backDrop', '\tlocal back = Instance.new("Frame")')

    def test_pass31_guard(self) -> None:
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
        for token in ['Ability plate rail left', 'Ability plate rail right', 'Stat plate rail left', 'Stat plate rail right', 'Page pill corner top left', 'Page pill corner top right', 'Page pill corner bottom left', 'Page pill corner bottom right', 'Sentence plate rail left', 'Sentence plate rail right', 'Binder rule cap left', 'Binder rule cap right', 'Mount corner top left', 'Mount corner top right', 'Detail mount corner top left', 'Detail mount corner top right', 'Reveal chip corner bottom left', 'Reveal chip corner bottom right', 'Back drop side rail left', 'Back drop side rail right']:
            self.assertIn(token, all_body, token)
        fix_block = '-- pass 39: bring the wider floating cards closer to the camera, still right of the shoulder\n-- pass 40: keep the full 4.0 card size; the lead card clears the FOLLOW THE BEAMS board and the\n-- Lost Meridian portal by moving further right and lower while staying close on z\n-- pass 41: taller portrait card pulled back to the shoulder; lead offset 4.8, -1.7, 5.8, cards stay spaced\nlocal OFFSETS = {\n\t[1] = CFrame.new(4.8, -1.7, 5.8),\n\t[2] = CFrame.new(10.2, -1.0, 6.2),\n\t[3] = CFrame.new(15.2, -1.7, 5.6),\n}'
        self.assertIn(fix_block, comp_body)
        self.assertNotIn("CFrame.new(3.2, 3.4, 4.4)", comp_body)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass31_round{n:02d}.py").exists(), n)
        self.assertTrue((TESTS / "card_pass31_pin.py").exists())
        self.assertTrue((TESTS / "test_card_pass31_fix_companion_overlap.py").exists())



if __name__ == "__main__":
    unittest.main(verbosity=2)
