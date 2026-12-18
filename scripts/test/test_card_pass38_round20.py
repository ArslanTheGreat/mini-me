"""Pass 38 round 20: Tier ink plate rail cap top right and pass 38 guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass38_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / "scripts" / "test"


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Tier ink plate rail cap top right', '\tlocal tierInkPlateRailCapTopRight = frame(tierInkPlate, "Tier ink plate rail cap top right", UDim2.fromScale(0.96, 0.11), UDim2.fromScale(0.02, 0.04), FRAME_RIM)\n\ttierInkPlateRailCapTopRight.BackgroundTransparency = 0.65\n\ttierInkPlateRailCapTopRight.ZIndex = 6', 'local tierInkPlateRailRight = frame(tierInkPlate, "Tier ink plate rail right"', 'local tierInkPlateRailFootLeft = frame(tierInkPlate, "Tier ink plate rail foot left"')

    def test_pass38_guard(self) -> None:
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
        for name in ("Reveal top band cap left", "Reveal top band cap right", "Reveal mount top cap left", "Reveal mount top cap right",
                     "Description strap cap left", "Description strap cap right", "Description strap corner top left", "Description strap corner top right",
                     "Description strap corner bottom left", "Description strap corner bottom right", "Sentence plate rail cap top left",
                     "Sentence plate rail cap top right", "Sentence plate rail cap bottom left", "Sentence plate rail cap bottom right",
                     "Detail mount top cap left", "Detail mount top cap right", "Stat plate rail cap top left", "Stat plate rail cap top right",
                     "Tier ink plate rail cap top left", "Tier ink plate rail cap top right"):
            self.assertIn(name, all_body, name)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass38_round{n:02d}.py").exists(), n)
        self.assertTrue((TESTS / "card_pass38_pin.py").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
