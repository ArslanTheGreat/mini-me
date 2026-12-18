"""Pass 14 round 20: reveal mount right side line plus the pass 14 guard."""

from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CARDS = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CARDS = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"
TESTS = ROOT / "scripts" / "test"


class CardPass14Round20(unittest.TestCase):
    def test_reveal_mount_right(self) -> None:
        body = CARDS.read_text(encoding="utf-8")
        clean = (
            'local cinemaMountRight = Instance.new("Frame")\n'
            'cinemaMountRight.Name = "Reveal mount right"\n'
            'cinemaMountRight.Position = UDim2.new(1, -2, 0, 2)\n'
            'cinemaMountRight.Size = UDim2.new(0, 1, 1, -4)\n'
            'cinemaMountRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n'
            'cinemaMountRight.BackgroundTransparency = 0.7\n'
            'cinemaMountRight.BorderSizePixel = 0\n'
            'cinemaMountRight.ZIndex = 40\n'
            'cinemaMountRight.Parent = cinemaMount'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('cinemaMountLeft.Parent = cinemaMount'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local cinemaCard = Instance.new("Frame")'))
        self.assertEqual(body.count('"Reveal mount right"'), 1)

    def test_pass14_guard(self) -> None:
        art_body = ART.read_text(encoding="utf-8")
        cards_body = CARDS.read_text(encoding="utf-8")
        comp_body = COMP.read_text(encoding="utf-8")
        for beta, mapped in ((ART, MAP_ART), (CARDS, MAP_CARDS), (COMP, MAP_COMP)):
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
        all_body = art_body + cards_body + comp_body
        for token in ('"Frame corner"', 'attackLabel.TextStrokeColor3 = TITLE_BAR_INK',
                      'statLabel.TextStrokeColor3 = TITLE_BAR_INK', '"Band rule"',
                      '"Page corner"', '"Description right"', '"Page stat side"',
                      '"Tag plate"', '"Text box side"', '"Mount left"', '"Mount right"',
                      'head.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)', '"Scroll rim"',
                      'b.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)',
                      '"Detail mount left"', '"Detail mount right"',
                      '"Reveal mount left"', '"Back drop corner"', '"Back frame corner"',
                      '"Reveal mount right"', 'local cardsOn = false'):
            self.assertIn(token, all_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass14_round{n:02d}.py").exists(), n)


if __name__ == "__main__":
    unittest.main(verbosity=2)
