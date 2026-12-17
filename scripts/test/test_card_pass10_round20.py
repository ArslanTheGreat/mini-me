"""Pass 10 round 20: the tap page top line plus the pass 10 guard."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src(path=CLIENT):
    return path.read_text(encoding="utf-8")


import re
import unittest
from pathlib import Path

ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CARDS = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CARDS = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"
TESTS = ROOT / "scripts" / "test"


class CardPass10Round20(unittest.TestCase):
    def test_page_top_line(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal pageTop = frame(page, "Page top", UDim2.fromScale(0.06, 0.034), UDim2.fromScale(0.88, 0.003), FRAME_RIM)\n'
            '\tpageTop.BackgroundTransparency = 0.6\n'
            '\tpageTop.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('pageBase.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local band = frame(page, "Page band"'))
        self.assertEqual(body.count('"Page top"'), 1)

    def test_pass10_guard(self) -> None:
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
        all_body = art_body + cards_body + comp_body
        for token in ('"Art base"', '"Rarity end"', '"Frame left"', '"Page stat foot"', '"Description foot"',
                      "filterBar.Visible = scrollY >= 52 + barH + 4",
                      'if g.id ~= nil and not (type(g.id) == "number" and g.id ~= g.id) then',
                      'string.match(heading.Text, "%S") == nil', 'string.match(displayName, "%S") == nil',
                      'if cinemaName.Text == "" then', 'if type(on) == "boolean" then',
                      '"Back shadow base"', 'cinemaLine.TextStrokeColor3 = Color3.fromRGB(8, 6, 10)',
                      '"Plate top"', '"Page base"', '"Rarity start"', 'string.find(revealChip.Text, "%c")',
                      'string.match(slotId, "%S") == nil', 'string.find(edge, "%S")', '"Page top"',
                      "function CardArt.safeRow(g)"):
            self.assertIn(token, all_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass10_round{n:02d}.py").exists(), n)


if __name__ == "__main__":
    unittest.main(verbosity=2)
