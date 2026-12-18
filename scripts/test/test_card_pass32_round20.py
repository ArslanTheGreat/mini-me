"""Pass 32 round 20: Mount lip cap right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Mount lip cap right', '\t\t\t\tlocal mountLipCapRight = Instance.new("Frame")\n\t\t\t\tmountLipCapRight.Name = "Mount lip cap right"\n\t\t\t\tmountLipCapRight.Position = UDim2.new(1, -2, 0, 0)\n\t\t\t\tmountLipCapRight.Size = UDim2.fromOffset(1, 2)\n\t\t\t\tmountLipCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\t\t\tmountLipCapRight.BackgroundTransparency = 0.5\n\t\t\t\tmountLipCapRight.BorderSizePixel = 0\n\t\t\t\tmountLipCapRight.ZIndex = 1\n\t\t\t\tmountLipCapRight.Parent = mount', '\t\t\t\tmountLipCapLeft.ZIndex = 1', '\t\t\t\tlocal mountRail = Instance.new("Frame")')

    def test_pass32_guard(self) -> None:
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
        for token in ['Frame top lip cap left', 'Frame top lip cap right', 'Tier ink plate rail left', 'Tier ink plate rail right', 'Page title core rail left', 'Page title core rail right', 'Description strap cap top', 'Description strap cap bottom', 'Edge mount lip cap left', 'Edge mount lip cap right', 'Detail top band cap left', 'Detail top band cap right', 'Detail mount rail cap left', 'Detail mount rail cap right', 'Mount corner bottom left', 'Mount corner bottom right', 'Back medallion side rail left', 'Back medallion side rail right', 'Mount lip cap left', 'Mount lip cap right']:
            self.assertIn(token, all_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass32_round{n:02d}.py").exists(), n)
        self.assertTrue((TESTS / "card_pass32_pin.py").exists())



if __name__ == "__main__":
    unittest.main(verbosity=2)
