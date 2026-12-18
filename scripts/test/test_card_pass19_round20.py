"""Pass 19 round 20: the tap page gets a quiet base edge and pass 19 gets its guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass19_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_page_base_edge_line_and_pass_19_guard(self) -> None:
        check_pin(self, ART, MAP_ART, '"Page base edge"', '\tlocal pageBaseEdge = frame(page, "Page base edge", UDim2.fromScale(0.06, 0.990), UDim2.fromScale(0.88, 0.003), FRAME_INK)\n\tpageBaseEdge.BackgroundTransparency = 0.55\n\tpageBaseEdge.ZIndex = 2', '\tpageBaseBar.ZIndex = 3\n', '\tlocal pageTop = frame(page, "Page top"')

    def test_pass19_guard(self) -> None:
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
            self.assertNotIn('Instance.new(\"UITextSizeConstraint\")', body)
            for font in re.findall(r'Enum\.Font\.(\w+)', body):
                self.assertTrue(font.startswith('BuilderSans'), font)
        self.assertEqual(art_body.count('TextScaled = true'), 1)
        self.assertEqual(art_body.count('corner.CornerRadius = UDim.new(0, CardArt.RADIUS)'), 2)
        self.assertEqual(cards_body.count('Color3.fromRGB(186, 146, 84)'), 0)
        self.assertEqual(comp_body.count('local cardsOn = false'), 1)
        all_body = art_body + cards_body + comp_body
        for token in ('"Text box top"', '"Text box base"', '"Plate base"', '"Page pill top"', '"Bond track base"', '"Edge mount lip"', '"Edge mount foot"', '"Detail side left"', '"Detail side right"', '"Reveal foot band"', '"Reveal name edge"', '"Back medallion top"', '"Page base edge"', 'detailGirlId ~= nil and (type(detailGirlId) == "string"', 'if detailTitle ~= nil then', 'if input.KeyCode == Enum.KeyCode.Escape then\n\t\tdetailGirlId = nil', '\t\t\t\t\t\tif not (type(girl.id) == "string" or (type(girl.id) == "number" and girl.id == girl.id', '\t\t\tif not (type(girl.id) == "string" or (type(girl.id) == "number" and girl.id == girl.id', 'local printId = string.gsub(tostring(girlId), "%c+", " ")', 'level = math.max(0, math.min(999, math.floor(level)))', 'bondPercent = math.max(0, math.min(100, math.floor(bondPercent)))', 'local cardsOn = false'):
            self.assertIn(token, all_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f'test_card_pass19_round{n:02d}.py').exists(), n)
        self.assertTrue((TESTS / 'card_pass19_pin.py').exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
