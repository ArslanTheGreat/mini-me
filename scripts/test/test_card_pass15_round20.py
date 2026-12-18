"""Pass 15 round 20: page stat strip right inner side line plus the pass 15 guard."""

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


class CardPass15Round20(unittest.TestCase):
    def test_page_stat_right(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal statRight = frame(statStrip, "Page stat right", UDim2.fromScale(0.965, 0.24), UDim2.fromScale(0.015, 0.52), FRAME_RIM)\n'
            '\tstatRight.BackgroundTransparency = 0.7\n'
            '\tstatRight.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('statLip.ZIndex = 3'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local facts = text(page, "Facts"'))
        self.assertEqual(body.count('"Page stat right"'), 1)

    def test_pass15_guard(self) -> None:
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
        for token in ('"Frame bracket"', '"Frame rail left"', '"Frame rail right"',
                      '"Title lip"', '"Band lip"', '"Rarity top rail"', '"Rarity base rail"',
                      '"Art bracket"', '"Text box rail"', '"Page title lip"', '"Page band edge"',
                      '"Page pill edge"', '"Page stat lip"', '"Bond track lip"', '"Page top lip"',
                      '"Title accent"', '"Art rank line"', '"Frame top lip"',
                      '"Page title accent"', '"Description accent"', '"Page stat right"',
                      'local cardsOn = false'):
            self.assertIn(token, all_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass15_round{n:02d}.py").exists(), n)


if __name__ == "__main__":
    unittest.main(verbosity=2)
