"""Pass 7 round 20: columns guards a bad gap type, plus the pass 7 guard."""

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


def art() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass7Round20(unittest.TestCase):
    def test_columns_gap_type_guard(self) -> None:
        body = art()
        clean = "\tif type(gap) ~= \"string\" and type(gap) ~= \"number\" then\n\t\tgap = 6\n\tend"
        pinned = "\tlocal g = tonumber(gap) or 6\n\tif g ~= g or g == math.huge or g == -math.huge or g < 0 then\n\t\tg = 6\n\tend"
        self.assertIn(clean, body)
        self.assertIn(pinned, body)
        self.assertLess(body.index(clean), body.index(pinned))
        self.assertLess(body.index(pinned), body.index("local w = tonumber(width)"))
        self.assertEqual(body.count("type(gap) ~= \"string\" and type(gap) ~= \"number\""), 1)

    def test_pass7_guard(self) -> None:
        art_body = art()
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
        for token in ("local function safeNumber(value)", 'type(value) ~= "string" and type(value) ~= "number"',
                      "opts = { count = nil, bond = opts.bond, met = opts.met }", 'if type(fresh) == "table" then',
                      "local function partyList()", 'if type(g) == "table" and g.id == id then',
                      'local party = type(state.party) == "table" and state.party or {}',
                      'local list = type(state.girls) == "table" and state.girls or {}',
                      'type(state.party) == "table" and #state.party > 1', "screenH == math.huge",
                      "local maxScrollY = math.max(52, screenH - 80 - 60)", "if maxFit > 3 then",
                      "rankBadge.BackgroundTransparency = 0", "Back rim line",
                      'type(girlId) ~= "string" and type(girlId) ~= "number"', "AutoButtonColor = false",
                      "local fresh = StateFn:InvokeServer()"):
            self.assertIn(token, art_body + cards_body + comp_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass7_round{n:02d}.py").exists(), n)


if __name__ == "__main__":
    unittest.main(verbosity=2)
