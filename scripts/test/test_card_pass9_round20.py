"""Pass 9 round 20: the tap page description box top highlight plus the pass 9 guard."""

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


class CardPass9Round20(unittest.TestCase):
    def test_description_box_top(self) -> None:
        body = art()
        clean = (
            '\tlocal sentenceTop = frame(sentenceBox, "Description top", UDim2.fromScale(0.04, 0.04), UDim2.fromScale(0.92, 0.02), TITLE_HIGHLIGHT_INK)\n'
            '\tsentenceTop.BackgroundTransparency = 0.5\n'
            '\tsentenceTop.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("sentenceEdge.Parent = sentenceBox"), body.index(clean))
        self.assertLess(body.index(clean), body.index('local sentenceRaw = type(g.ability) == "string"'))
        self.assertEqual(body.count('"Description top"'), 1)

    def test_pass9_guard(self) -> None:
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
        all_body = art_body + cards_body + comp_body
        for token in ("Back shadow edge", "Frame base edge", "Badge foot", "Page rank foot", "Bond fill top",
                      "local viewW = (camera and camera.ViewportSize.X) or 0",
                      '"eyeColour", "trim", "eye" }', "local headingFallback =", "local revealFallback =",
                      "type(girlId) == \"number\" and (girlId ~= girlId", 'slot.Name = "Slot ?"',
                      "local n = tonumber(asset) or 0", 'familyText = "?"', '"Title base"', '"Page title base"',
                      '"Page band cap"', '"Page stat top"', 'string.find(zoneName, "%S")', "local chipId =",
                      "Description top", "function CardArt.safeRow(g)"):
            self.assertIn(token, all_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass9_round{n:02d}.py").exists(), n)


if __name__ == "__main__":
    unittest.main(verbosity=2)
