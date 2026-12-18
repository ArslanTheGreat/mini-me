"""Pass 33 round 20: Edge mount foot end right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass33_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Edge mount foot end right', '\t\tlocal edgeMountFootEndRight = Instance.new("Frame")\n\t\tedgeMountFootEndRight.Name = "Edge mount foot end right"\n\t\tedgeMountFootEndRight.Position = UDim2.new(1, -4, 1, -4)\n\t\tedgeMountFootEndRight.Size = UDim2.fromOffset(2, 1)\n\t\tedgeMountFootEndRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\t\tedgeMountFootEndRight.BackgroundTransparency = 0.75\n\t\tedgeMountFootEndRight.BorderSizePixel = 0\n\t\tedgeMountFootEndRight.ZIndex = 1\n\t\tedgeMountFootEndRight.Parent = edgeMount', '\t\tedgeMountFootEndLeft.ZIndex = 1', '\t\tlocal edgeMountLeft = Instance.new("Frame")')

    def test_pass33_guard(self) -> None:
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
        for token in ['Tier underline cap left', 'Tier underline cap right', 'Stat underline cap left', 'Stat underline cap right', 'Description accent cap left', 'Description accent cap right', 'Edge mount rail cap left', 'Edge mount rail cap right', 'Mount rail cap left', 'Mount rail cap right', 'Back shadow corner top left', 'Back shadow corner top right', 'Back shadow corner bottom left', 'Back shadow corner bottom right', 'Detail mount corner bottom left', 'Detail mount corner bottom right', 'Mount foot end left', 'Mount foot end right', 'Edge mount foot end left', 'Edge mount foot end right']:
            self.assertIn(token, all_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass33_round{n:02d}.py").exists(), n)
        self.assertTrue((TESTS / "card_pass33_pin.py").exists())



if __name__ == "__main__":
    unittest.main(verbosity=2)
