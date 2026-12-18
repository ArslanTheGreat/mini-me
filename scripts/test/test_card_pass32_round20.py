"""Pass 32 round 20: Back shadow corner bottom right and pass 32 guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / "scripts" / "test"


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, COMP, MAP_COMP, 'Back shadow corner bottom right', '\tlocal backShadowCornerBottomRight = Instance.new("Frame")\n\tbackShadowCornerBottomRight.Name = "Back shadow corner bottom right"\n\tbackShadowCornerBottomRight.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackShadowCornerBottomRight.Position = UDim2.fromScale(0.92, 0.92)\n\tbackShadowCornerBottomRight.Size = UDim2.fromScale(0.03, 0.03)\n\tbackShadowCornerBottomRight.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\n\tbackShadowCornerBottomRight.BackgroundTransparency = 0.85\n\tbackShadowCornerBottomRight.BorderSizePixel = 0\n\tbackShadowCornerBottomRight.ZIndex = 0\n\tbackShadowCornerBottomRight.Parent = backShadow', 'backShadowRight.Parent = backShadow', 'local backDrop = Instance.new("Frame")')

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
        self.assertEqual(art_body.count("corner.CornerRadius = UDim.new(0, CardArt.RADIUS)"), 2)
        self.assertEqual(cards_body.count("Color3.fromRGB(186, 146, 84)"), 0)
        self.assertEqual(comp_body.count("local cardsOn = true"), 1)
        all_body = art_body + cards_body + comp_body
        self.assertIn('Title lip cap left', all_body, 'Title lip cap left')
        self.assertIn('Title lip cap right', all_body, 'Title lip cap right')
        self.assertIn('Edge mount lip cap left', all_body, 'Edge mount lip cap left')
        self.assertIn('Edge mount lip cap right', all_body, 'Edge mount lip cap right')
        self.assertIn('Mount lip cap left', all_body, 'Mount lip cap left')
        self.assertIn('Mount lip cap right', all_body, 'Mount lip cap right')
        self.assertIn('Detail mount rail cap left', all_body, 'Detail mount rail cap left')
        self.assertIn('Detail mount rail cap right', all_body, 'Detail mount rail cap right')
        self.assertIn('Binder rule cap left', all_body, 'Binder rule cap left')
        self.assertIn('Binder rule cap right', all_body, 'Binder rule cap right')
        self.assertIn('Edge mount foot cap left', all_body, 'Edge mount foot cap left')
        self.assertIn('Edge mount foot cap right', all_body, 'Edge mount foot cap right')
        self.assertIn('Detail mount foot cap left', all_body, 'Detail mount foot cap left')
        self.assertIn('Detail mount foot cap right', all_body, 'Detail mount foot cap right')
        self.assertIn('Reveal mount foot cap left', all_body, 'Reveal mount foot cap left')
        self.assertIn('Reveal mount foot cap right', all_body, 'Reveal mount foot cap right')
        self.assertIn('Back shadow corner top left', all_body, 'Back shadow corner top left')
        self.assertIn('Back shadow corner top right', all_body, 'Back shadow corner top right')
        self.assertIn('Back shadow corner bottom left', all_body, 'Back shadow corner bottom left')
        self.assertIn('Back shadow corner bottom right', all_body, 'Back shadow corner bottom right')
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass32_round{n:02d}.py").exists(), n)
        self.assertTrue((TESTS / "card_pass32_pin.py").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
