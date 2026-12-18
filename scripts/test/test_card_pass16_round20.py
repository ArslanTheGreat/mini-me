"""Pass 16 round 20: bold stone page base bar plus the pass 16 guard."""
from __future__ import annotations
import re
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass16_pin import ROOT, ART, MAP_ART, check_pin

CARDS = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CARDS = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"
TESTS = ROOT / "scripts" / "test"


class CardPass16Round20(unittest.TestCase):
    def test_page_base_bar(self) -> None:
        check_pin(
            self, "Page base bar",
            '\tlocal pageBaseBar = frame(page, "Page base bar", UDim2.fromScale(0.06, 0.975), UDim2.fromScale(0.88, 0.014), Color3.fromRGB(186, 176, 158))\n'
            '\tpageBaseBar.BackgroundTransparency = 0.35\n'
            '\tpageBaseBar.ZIndex = 3',
            'pageBase.ZIndex = 2', 'local pageTop = frame(page, "Page top"',
        )

    def test_pass16_guard(self) -> None:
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
        tokens = ('"Frame bracket"', '"Frame rail left"', '"Frame rail right"', '"Title lip"',
                  '"Band lip"', '"Rarity top rail"', '"Rarity base rail"', '"Art bracket"',
                  '"Text box rail"', '"Page title lip"', '"Page band edge"', '"Page pill edge"',
                  '"Page stat lip"', '"Bond track lip"', '"Page top lip"', '"Title accent"',
                  '"Art rank line"', '"Frame top lip"', '"Page title accent"', '"Description accent"',
                  '"Page stat right"', '"Name plate"', '"Title edge"', '"Name bar"', '"Title foot"',
                  '"Art header"', '"Art foot band"', '"Token backing"', '"Tier plate"',
                  '"Rarity strap"', '"Tier underline"', '"Ability rule bold"', '"Stat underline"',
                  '"Frame base bar"', '"Page title strap"', '"Page title band"', '"Page pill lead"',
                  '"Description strap"', '"Page facts rule"', '"Bond band"', '"Page base bar"',
                  "local cardsOn = false")
        for token in tokens:
            self.assertIn(token, art_body + cards_body + comp_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass16_round{n:02d}.py").exists(), n)


if __name__ == "__main__":
    unittest.main(verbosity=2)
