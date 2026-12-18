"""Pass 28 round 20: Ability blank fallback guard and pass 28 guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass28_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / "scripts" / "test"


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, "if raw ~= \"\" and string.find(full, \"%S\") == nil then", """	local full = string.gsub(raw, "%c+", " ")
	if raw ~= "" and string.find(full, "%S") == nil then
		full = "?"
	end""", '	local raw = type(g.ability) == "string" and g.ability or ""', '	local head, rest = string.match(full, "^([^:]+):%s*(.+)$")')


    def test_pass28_guard(self) -> None:
        art_body = ART.read_text(encoding="utf-8")
        cards_body = CLIENT.read_text(encoding="utf-8")
        comp_body = COMP.read_text(encoding="utf-8")
        for beta, mapped in ((ART, MAP_ART), (CLIENT, MAP_CLIENT), (COMP, MAP_COMP)):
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
        self.assertEqual(comp_body.count("local cardsOn = true"), 1)
        all_body = art_body + cards_body + comp_body
        for token in ['Bond line plate top rail', 'Bond line plate base rail', 'Facts plate corner top left', 'Facts plate corner top right', 'Facts plate corner bottom left', 'Facts plate corner bottom right', 'Heritage plate corner top left', 'Heritage plate corner top right', 'Heritage plate corner bottom left', 'Heritage plate corner bottom right', 'Bond line plate corner top left', 'Bond line plate corner top right', 'Bond line plate corner bottom left', 'Bond line plate corner bottom right', 'Bond track corner bottom left', 'Bond track corner bottom right', 'Page title top corner left', 'Page title top corner right', 'Header line cap left', 'Header line cap right', 'if raw ~= "" and string.find(full, "%S") == nil then']:
            self.assertIn(token, all_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass28_round{n:02d}.py").exists(), n)
        self.assertTrue((TESTS / "card_pass28_pin.py").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
