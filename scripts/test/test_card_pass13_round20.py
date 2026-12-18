"""Pass 13 round 20: reveal mount base line plus the pass 13 guard."""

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


class CardPass13Round20(unittest.TestCase):
    def test_reveal_mount_base(self) -> None:
        body = CARDS.read_text(encoding="utf-8")
        clean = (
            'local cinemaMountBase = Instance.new("Frame")\n'
            'cinemaMountBase.Name = "Reveal mount base"\n'
            'cinemaMountBase.Position = UDim2.new(0, 2, 1, -2)\n'
            'cinemaMountBase.Size = UDim2.new(1, -4, 0, 1)\n'
            'cinemaMountBase.BackgroundColor3 = Color3.fromRGB(23, 19, 16)\n'
            'cinemaMountBase.BackgroundTransparency = 0.55\n'
            'cinemaMountBase.BorderSizePixel = 0\n'
            'cinemaMountBase.ZIndex = 40\n'
            'cinemaMountBase.Parent = cinemaMount'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("cinemaMountTop.Parent = cinemaMount"), body.index(clean))
        self.assertLess(body.index(clean), body.index('local cinemaCard = Instance.new("Frame")'))
        self.assertEqual(body.count('"Reveal mount base"'), 1)

    def test_pass13_guard(self) -> None:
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
        for token in ('pageRankText.TextScaled = false', 'pillText.TextScaled = false',
                      'pillText.TextStrokeColor3 = TITLE_BAR_INK', 'heritageLine.TextScaled = false',
                      'heritageLine.Position = UDim2.fromScale(0.09, 0.938)',
                      '"Title cap"', '"Page title start"', '"Page title end"', '"Description side"',
                      'b.Font = if name == "ALL" then Enum.Font.BuilderSansBold else Enum.Font.BuilderSans',
                      'b.BackgroundColor3 = if name == "ALL" then Color3.fromRGB(40, 34, 30) else Color3.fromRGB(26, 22, 26)',
                      '"Edge mount"', '"Edge mount top"', '"Edge mount base"',
                      '"Reveal mount"', '"Reveal mount top"', '"Reveal mount base"',
                      'ScrollBarImageColor3 = Color3.fromRGB(110, 103, 92)',
                      'countLabel.TextStrokeColor3', 'pageHint.TextStrokeColor3',
                      '"Back corner"', 'local cardsOn = false'):
            self.assertIn(token, all_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass13_round{n:02d}.py").exists(), n)


if __name__ == "__main__":
    unittest.main(verbosity=2)
