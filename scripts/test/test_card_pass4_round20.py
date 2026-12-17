"""Pass 4 round 20: clean ability text and the pass 4 static guard."""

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


class CardPass4Round20(unittest.TestCase):
    def test_ability_parts_clean(self) -> None:
        body = art()
        block = body[body.index("local function abilityParts(g)"):body.index("CardArt.abilityParts = abilityParts")]
        self.assertIn('\tlocal raw = type(g.ability) == "string" and g.ability or ""', block)
        self.assertIn('\tlocal full = string.gsub(raw, "%c+", " ")', block)
        self.assertLess(block.index("local raw ="), block.index("local full ="))
        self.assertLess(block.index("local full ="), block.index("local head, rest = string.match"))
        self.assertIn('return full, ""', block)

    def test_pass4_guard(self) -> None:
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
        for name in ("Frame bevel", "Art top", "Badge edge", "Band foot", "Back edge", "Back inset",
                     "Page band foot", "Page divider"):
            self.assertIn(name, art_body + comp_body)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass4_round{n:02d}.py").exists(), n)


if __name__ == "__main__":
    unittest.main(verbosity=2)
