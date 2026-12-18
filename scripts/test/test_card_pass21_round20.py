"""Pass 21 round 20: Edge slot control cleanup plus pass 21 guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass21_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'slot.Name = string.gsub(slot.Name, "%c+", " ")', '\t\tslot.Name = string.gsub(slot.Name, "%c+", " ")\n', '\t\tif string.match(slotId, "%S") == nil then\n\t\t\tslot.Name = "Slot" .. " ?"\n\t\tend\n', '\t\t-- margin from the edge')

    def test_pass21_guard(self) -> None:
        art_body = ART.read_text(encoding='utf-8')
        cards_body = CLIENT.read_text(encoding='utf-8')
        comp_body = COMP.read_text(encoding='utf-8')
        for beta, mapped in ((ART, MAP_ART), (CLIENT, MAP_CLIENT), (COMP, MAP_COMP)):
            self.assertEqual(beta.read_text(encoding='utf-8'), mapped.read_text(encoding='utf-8'))
        for body in (art_body, cards_body, comp_body):
            for banned in ('rainbow', 'halo', 'glow'):
                self.assertNotIn(banned, body.lower())
            self.assertNotIn('TweenService', body)
            self.assertNotIn('TweenInfo', body)
            self.assertNotIn('Instance.new("UITextSizeConstraint")', body)
            for font in re.findall(r'Enum\.Font\.(\w+)', body):
                self.assertTrue(font.startswith('BuilderSans'), font)
        self.assertEqual(art_body.count('TextScaled = true'), 1)
        self.assertEqual(art_body.count('corner.CornerRadius = UDim.new(0, CardArt.RADIUS)'), 2)
        self.assertEqual(cards_body.count('Color3.fromRGB(186, 146, 84)'), 0)
        self.assertEqual(comp_body.count('local cardsOn = false'), 1)
        all_body = art_body + cards_body + comp_body
        for token in ('"Name plate left"',
            '"Name plate right"',
            '"Art inset top"',
            '"Art inset bottom"',
            '"Text box right"',
            '"Rarity divider"',
            '"Page side left"',
            '"Page side right"',
            '"Page divider left"',
            '"Page divider right"',
            '"Description foot inner"',
            '"Bond track left"',
            '"Bond track right"',
            '"Edge mount foot line"',
            '"Detail mount rail top"',
            '"Reveal name edge right"',
            'heading.Text = string.gsub(heading.Text, "%c+", " ")',
            'local safeFactsRow = {}',
            'for id, _ in pairs(byId) do',
            'slot.Name = string.gsub(slot.Name, "%c+", " ")'):
            self.assertIn(token, all_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f'test_card_pass21_round{n:02d}.py').exists(), n)
        self.assertTrue((TESTS / 'card_pass21_pin.py').exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
