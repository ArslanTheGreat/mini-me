"""Pass 20 round 20: Back medallion foot line plus pass 20 guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass20_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_back_medallion_foot_line_and_pass_20_guard(self) -> None:
        check_pin(self, COMP, MAP_COMP, '"Back medallion foot"', '\tlocal backMedallionFoot = Instance.new("Frame")\n\tbackMedallionFoot.Name = "Back medallion foot"\n\tbackMedallionFoot.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackMedallionFoot.Position = UDim2.fromScale(0.5, 0.82)\n\tbackMedallionFoot.Size = UDim2.fromScale(0.3, 0.04)\n\tbackMedallionFoot.BackgroundColor3 = Color3.fromRGB(23, 19, 16)\n\tbackMedallionFoot.BackgroundTransparency = 0.35\n\tbackMedallionFoot.BorderSizePixel = 0\n\tbackMedallionFoot.ZIndex = 1\n\tbackMedallionFoot.Parent = backMedallion\n', 'backMedallionTop.Name = "Back medallion top"', '\t\t{ 0.06, 0.08, 0.10, 0.012 }')


    def test_pass20_guard(self) -> None:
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
        for token in ('"Name plate top"'
            '"Name plate base"'
            '"Art inset left"'
            '"Art inset right"'
            '"Page pill base"'
            '"Detail mount lip"'
            '"Detail mount foot"'
            '"Edge mount side left"'
            '"Edge mount side right"'
            '"Mount rail top"'
            '"Back inset side left"'
            '"Back inset side right"'
            '"Reveal line edge"'
            '"Back spine top"'
            '"Page divider base"'
            '"Back medallion foot"'
            'if not (type(girlId) == "string" or (type(girlId) == "number" and girlId == girlId and girlId ~= math.huge and girlId ~= -math.huge)) then'
            'for id in pairs(byId) do'
            'local chipFallbackClean = string.gsub(revealChip.Text, "%c+", " ")'
            'table.insert(others, g)'):
            self.assertIn(token, all_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f'test_card_pass20_round{n:02d}.py').exists(), n)
        self.assertTrue((TESTS / 'card_pass20_pin.py').exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
