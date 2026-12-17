"""Pass 11 round 20: the title start line plus the pass 11 guard."""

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


class CardPass11Round20(unittest.TestCase):
    def test_title_start_line(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal titleStart = frame(root, "Title start", UDim2.fromOffset(6, 7), UDim2.fromOffset(1, 30), FRAME_RIM)\n'
            '\ttitleStart.BackgroundTransparency = 0.6\n'
            '\ttitleStart.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('titleEnd.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- 2. the art window'))
        self.assertEqual(body.count('"Title start"'), 1)

    def test_pass11_guard(self) -> None:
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
        for token in ('"Back inset top"', '"Binder rule"', '"Mount base"', '"Mount top"', '"Detail top"',
                      '"Detail rule"', '"Detail foot"', '"Detail mount"',
                      'if input.KeyCode == Enum.KeyCode.Escape and detail and detail.Visible then',
                      'detailTitle.Text = "CARD - " .. detailName',
                      'detailScroll.CanvasPosition = Vector2.zero', 'detailTitle.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)',
                      'local idOk = type(id) == "string"', 'sentence.TextTruncate = Enum.TextTruncate.AtEnd',
                      '"Back drop base"', 'if girl.met and girl.id ~= nil and not (type(girl.id) == "number"',
                      '\tdetailGirlId = nil\nend)', 'if detailTitle then', '"Title end"', '"Title start"'):
            self.assertIn(token, all_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass11_round{n:02d}.py").exists(), n)


if __name__ == "__main__":
    unittest.main(verbosity=2)
