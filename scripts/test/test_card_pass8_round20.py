"""Pass 8 round 20: numeric id blank name fallback on the card face, plus the pass 8 guard."""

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


class CardPass8Round20(unittest.TestCase):
    def test_face_numeric_id_fallback(self) -> None:
        body = art()
        clean = (
            '\tif type(g.name) == "string" and displayName == "" and type(g.id) == "number" and g.id == g.id and g.id ~= math.huge and g.id ~= -math.huge then\n'
            '\t\tdisplayName = tostring(g.id)\n'
            '\tend'
        )
        self.assertIn(clean, body)
        pinned = '\t\tdisplayName = type(g.id) == "string" and g.id or ""\n\tend'
        self.assertIn(pinned, body)
        self.assertLess(body.index(pinned), body.index(clean))
        self.assertLess(body.index(clean), body.index('local zoneName = type(g.zoneName) == "string"'))
        self.assertEqual(body.count("displayName = tostring(g.id)"), 1)

    def test_pass8_guard(self) -> None:
        art_body = art()
        cards_body = CARDS.read_text(encoding="utf-8")
        comp_body = COMP.read_text(encoding="utf-8")
        for beta, mapped in ((ART, MAP_ART), (CARDS, MAP_CARDS), (COMP, MAP_COMP)):
            self.assertEqual(beta.read_text(encoding="utf-8"), mapped.read_text(encoding="utf-8"))
        all_body = art_body + cards_body + comp_body
        for body in (art_body, cards_body, comp_body):
            for banned in ("rainbow", "halo", "glow"):
                self.assertNotIn(banned, body.lower())
            self.assertNotIn("TweenService", body)
            self.assertNotIn("TweenInfo", body)
            self.assertNotIn('Instance.new("UITextSizeConstraint")', body)
            for font in re.findall(r"Enum\.Font\.(\w+)", body):
                self.assertTrue(font.startswith("BuilderSans"), font)
        self.assertEqual(art_body.count("TextScaled = true"), 1)
        for token in ("Back shadow", "Frame base", "Badge top", "Rarity lip", "Page rank top",
                      "local minScrollH = math.max(24, screenH - scrollY - 16)", "if gridW ~= gridW or gridW == math.huge then",
                      "if viewH < edgeTop + CardArt.H then", '"Slot " .. slotId', '"Card slot " .. slotId',
                      "local previousState = state", "local partyParts = {}", "function CardArt.safeRow(g)",
                      'not string.find(heading.Text, "%S")', "function CardArt.awaitsPicture(g)",
                      "local chipFallback =", 'type(width) ~= "string" and type(width) ~= "number"',
                      "displayName = tostring(g.id)"):
            self.assertIn(token, all_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass8_round{n:02d}.py").exists(), n)


if __name__ == "__main__":
    unittest.main(verbosity=2)
