"""Pass 12 round 20: the binder page title gets a dark stroke, plus the pass 12 guard."""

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


class CardPass12Round20(unittest.TestCase):
    def test_page_title_stroke(self) -> None:
        body = CARDS.read_text(encoding="utf-8")
        clean = (
            'pageTitle.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)\n'
            'pageTitle.TextStrokeTransparency = 0.5'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('pageTitle.TextColor3 = Color3.fromRGB(246, 240, 230)'), body.index(clean))
        self.assertLess(body.index(clean), body.index('pageTitle.Text = "YOUR CARDS"'))
        self.assertEqual(body.count('pageTitle.TextStrokeColor3'), 1)

    def test_pass12_guard(self) -> None:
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
        self.assertEqual(cards_body.count("Color3.fromRGB(186, 146, 84)"), 0,
                         "card UI keeps neutral stone, no gold accent")
        all_body = art_body + cards_body + comp_body
        for token in ('tag.TextStrokeColor3', 'where.TextStrokeColor3',
                      'heritageLine.TextColor3 = tint(trimOf(g), PAGE_INK, 0.55)',
                      'sentence.TextScaled = false', 'heading.TextScaled = false',
                      'bondLine.TextScaled = false', 'heritageRule.BackgroundTransparency = 0.5',
                      '"Page bevel"', '"Detail bevel"', '"Detail mount top"', '"Detail mount base"',
                      'detailTitle.TextWrapped = true', '"Back inset foot"', '"Back drop top"',
                      '"Back spine line"', '"Back shadow top"', 'pageTitle.TextStrokeColor3',
                      'local cardsOn = false'):
            self.assertIn(token, all_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass12_round{n:02d}.py").exists(), n)


if __name__ == "__main__":
    unittest.main(verbosity=2)
