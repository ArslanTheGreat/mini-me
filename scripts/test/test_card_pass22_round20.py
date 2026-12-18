"""Pass 22 round 20: Card name non-string fallback guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass22_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'displayName = string.gsub(tostring(g.id), "%c+", " ")', '\tif string.find(displayName, "%S") == nil and (type(g.id) == "string" or (type(g.id) == "number" and g.id == g.id and g.id ~= math.huge and g.id ~= -math.huge)) then\n\t\tdisplayName = string.gsub(tostring(g.id), "%c+", " ")\n\tend\n\tif string.find(displayName, "%S") == nil then\n\t\tdisplayName = "?"\n\tend\n', '\tif type(g.name) == "string" and string.match(displayName, "%S") == nil then\n\t\tdisplayName = "?"\n\tend\n', '\tlocal zoneName = type(g.zoneName) == "string" and g.zoneName or ""')


    def test_pass22_guard(self) -> None:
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
            import re
            for font in re.findall(r"Enum\.Font\.(\w+)", body):
                self.assertTrue(font.startswith("BuilderSans"), font)
        self.assertEqual(art_body.count("TextScaled = true"), 1)
        self.assertEqual(art_body.count("corner.CornerRadius = UDim.new(0, CardArt.RADIUS)"), 2)
        self.assertEqual(cards_body.count("Color3.fromRGB(186, 146, 84)"), 0)
        self.assertEqual(comp_body.count("local cardsOn = false"), 1)
        all_body = art_body + cards_body + comp_body
        for token in (
            '"Text box rail foot"',
            '"Token plate left"',
            '"Token plate right"',
            '"Rank badge side left"',
            '"Rank badge side right"',
            '"Page band edge foot"',
            '"Page facts left"',
            '"Page facts right"',
            '"Heritage rule left"',
            '"Heritage rule right"',
            '"Bond track top rail"',
            '"Edge mount side foot left"',
            '"Edge mount side foot right"',
            '"Detail mount foot line"',
            '"Reveal mount rail top"',
            '"Reveal name edge top"',
            '"Reveal name edge bottom"',
            'slot.Name = string.gsub(slot.Name, "%c+", " ")',
            'local cleanCardSlotName = string.gsub(slot.Name, "%c+", " ")',
            'local safeLevelRow = {}',
            'displayName = string.gsub(tostring(g.id), "%c+", " ")',
        ):
            self.assertIn(token, all_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass22_round{n:02d}.py").exists(), n)
        self.assertTrue((TESTS / "card_pass22_pin.py").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
