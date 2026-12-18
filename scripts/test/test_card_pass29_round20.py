"""Pass 29 round 20: Detail title plate corner bottom right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail title plate corner bottom right', 'local detailTitlePlateCornerBottomRight = Instance.new("Frame")\ndetailTitlePlateCornerBottomRight.Name = "Detail title plate corner bottom right"\ndetailTitlePlateCornerBottomRight.Position = UDim2.new(1, -7, 1, -3)\ndetailTitlePlateCornerBottomRight.Size = UDim2.fromOffset(1, 1)\ndetailTitlePlateCornerBottomRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailTitlePlateCornerBottomRight.BackgroundTransparency = 0.7\ndetailTitlePlateCornerBottomRight.BorderSizePixel = 0\ndetailTitlePlateCornerBottomRight.ZIndex = 39\ndetailTitlePlateCornerBottomRight.Parent = detailTitlePlate', 'detailTitlePlateCornerBottomLeft.Parent = detailTitlePlate', 'local detailRule = Instance.new("Frame")')

    def test_pass29_guard(self) -> None:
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
        for token in ['Ability rule cap left', 'Ability rule cap right', 'Rank badge corner top left', 'Rank badge corner top right', 'Rank badge corner bottom left', 'Rank badge corner bottom right', 'Binder band cap left', 'Binder band cap right', 'Detail top corner left', 'Detail top corner right', 'Detail foot band cap left', 'Reveal chip corner top left', 'Reveal chip corner top right', 'Back shadow side rail left', 'Back shadow side rail right', 'Back spine foot', 'Detail title plate corner top left', 'Detail title plate corner top right', 'Detail title plate corner bottom left', 'Detail title plate corner bottom right']:
            self.assertIn(token, all_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass29_round{n:02d}.py").exists(), n)
        self.assertTrue((TESTS / "card_pass29_pin.py").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
