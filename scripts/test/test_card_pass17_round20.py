"""Pass 17 round 20: bright stone heritage rule plus the pass 17 guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass17_pin import ROOT, ART, MAP_ART, check_pin

CARDS = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CARDS = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"
TESTS = ROOT / "scripts" / "test"


class T(unittest.TestCase):
    def test_heritage_rule_bright(self) -> None:
        check_pin(self, '"Heritage rule bright"',
            '\t\tlocal heritageRuleBright = frame(page, "Heritage rule bright", UDim2.fromScale(0.09, 0.933), UDim2.fromScale(0.82, 0.007), Color3.fromRGB(186, 176, 158))\n'
            '\t\theritageRuleBright.BackgroundTransparency = 0.3\n'
            '\t\theritageRuleBright.ZIndex = 4',
            'heritageRule.BackgroundTransparency = 0.5', 'heritageRule.ZIndex = 3')

    def test_pass17_guard(self) -> None:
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
        tokens = ('"Name plate"', '"Title edge"', '"Name bar"', '"Title foot"', '"Art header"',
                  '"Art foot band"', '"Token backing"', '"Tier plate"', '"Rarity strap"', '"Tier underline"',
                  '"Ability rule bold"', '"Stat underline"', '"Frame base bar"', '"Page title strap"',
                  '"Page title band"', '"Page pill lead"', '"Description strap"', '"Page facts rule"',
                  '"Bond band"', '"Page base bar"', '"Name ink plate"', '"Tier ink plate"', '"Ability plate"',
                  '"Stat plate"', '"Rank badge back"', '"Page title core"', '"Pill core"', '"Sentence plate"',
                  '"Facts plate"', '"Bond line plate"', '"Heritage plate"', '"Heritage rule bright"',
                  'nameLabel.TextStrokeTransparency = 0.35', 'attackLabel.TextStrokeTransparency = 0.3',
                  'statLabel.TextStrokeTransparency = 0.25', 'heading.TextStrokeColor3 = TITLE_BAR_INK',
                  'pillText.TextStrokeTransparency = 0.3', 'sentence.TextStrokeColor3 = TITLE_BAR_INK',
                  'bondLine.TextStrokeColor3 = TITLE_BAR_INK', 'heritageLine.TextStrokeColor3 = TITLE_BAR_INK',
                  "local cardsOn = false")
        for token in tokens:
            self.assertIn(token, art_body + cards_body + comp_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass17_round{n:02d}.py").exists(), n)


if __name__ == "__main__":
    unittest.main(verbosity=2)
