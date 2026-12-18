"""Pass 37 round 20: Detail mount top cap right and pass 37 guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass37_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / "scripts" / "test"


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail mount top cap right', 'local detailMountTopCapRight = Instance.new("Frame")\ndetailMountTopCapRight.Name = "Detail mount top cap right"\ndetailMountTopCapRight.Position = UDim2.new(1, -2, 0, 1)\ndetailMountTopCapRight.Size = UDim2.fromOffset(1, 1)\ndetailMountTopCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailMountTopCapRight.BackgroundTransparency = 0.60\ndetailMountTopCapRight.BorderSizePixel = 0\ndetailMountTopCapRight.ZIndex = 38\ndetailMountTopCapRight.Parent = detailMount', 'local detailMountTop = Instance.new("Frame")', 'local detailMountLip = Instance.new("Frame")')

    def test_pass37_guard(self) -> None:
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
        for name in ("Title lip cap left", "Title lip cap right", "Reveal top band cap left", "Reveal top band cap right",
                     "Reveal mount top cap left", "Reveal mount top cap right", "Description strap cap left", "Description strap cap right",
                     "Description strap corner top left", "Description strap corner top right", "Description strap corner bottom left", "Description strap corner bottom right",
                     "Title accent cap left", "Title accent cap right", "Sentence plate rail cap top left", "Sentence plate rail cap top right",
                     "Sentence plate rail cap bottom left", "Sentence plate rail cap bottom right", "Detail mount top cap left", "Detail mount top cap right"):
            self.assertIn(name, all_body, name)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass37_round{n:02d}.py").exists(), n)
        self.assertTrue((TESTS / "card_pass37_pin.py").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
