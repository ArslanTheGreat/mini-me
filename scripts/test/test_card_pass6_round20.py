"""Pass 6 round 20: blank string face name falls back to id, plus the pass 6 guard."""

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


class CardPass6Round20(unittest.TestCase):
    def test_blank_string_name_fallback(self) -> None:
        body = art()
        pinned = (
            '\tif type(g.name) ~= "string" then\n'
            '\t\tdisplayName = ""\n'
            '\tend'
        )
        clean = (
            '\tif type(g.name) == "string" and not string.find(displayName, "%S") then\n'
            '\t\tdisplayName = type(g.id) == "string" and g.id or ""\n'
            '\tend'
        )
        self.assertIn(pinned + "\n" + clean, body)
        self.assertLess(body.index(pinned + "\n" + clean), body.index('local zoneName = type(g.zoneName) == "string"'))
        self.assertLess(body.index(clean), body.index('line(root, "Name"'))
        self.assertEqual(body.count('not string.find(displayName, "%S")'), 1)

    def test_pass6_guard(self) -> None:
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
        for token in ("safeText", "Frame side", "Frame top", "Back drop edge", "Page rank badge", "Bond track edge",
                      "local edgeTop = 96 + 20", "screenW < 1 or screenW == math.huge", "head.TextTruncate",
                      "Enum.KeyCode.Escape", "cinemaConn:Disconnect()", "chipViewW", "heritageText", "nameW",
                      "sig = sig ..", "slot.X == math.huge", 'string.find(head, "%S")',
                      "displayName = type(g.id) == \"string\""):
            self.assertIn(token, art_body + cards_body + comp_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass6_round{n:02d}.py").exists(), n)


if __name__ == "__main__":
    unittest.main(verbosity=2)
