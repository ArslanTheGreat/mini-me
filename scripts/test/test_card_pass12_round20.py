"""Pass 12 round 20: the card back inset gets a quiet foot line and pass 12 has a single guard."""

from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"
TESTS = ROOT / "scripts" / "test"


def src(path=CLIENT):
    return path.read_text(encoding="utf-8")


class CardPass12Round20(unittest.TestCase):
    def test_back_inset_foot_line_and_pass_12_guard(self) -> None:
        body = src(COMP)
        clean = '\tlocal backInsetFoot = Instance.new("Frame")\n\tbackInsetFoot.Name = "Back inset foot"\n\tbackInsetFoot.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackInsetFoot.Position = UDim2.fromScale(0.5, 0.95)\n\tbackInsetFoot.Size = UDim2.fromScale(0.82, 0.018)\n\tbackInsetFoot.BackgroundColor3 = Color3.fromRGB(54, 47, 40)\n\tbackInsetFoot.BackgroundTransparency = 0.82\n\tbackInsetFoot.BorderSizePixel = 0\n\tbackInsetFoot.ZIndex = 0\n\tbackInsetFoot.Parent = backInset'
        self.assertIn(clean, body)
        self.assertLess(body.index('\tbackInsetTop.Parent = backInset\n'), body.index(clean))
        self.assertLess(body.index(clean), body.index('\tlocal holder = Instance.new("Frame")'))
        self.assertEqual(body.count('Back inset foot'), 1)
        self.assertEqual(COMP.read_text(encoding='utf-8'), MAP_COMP.read_text(encoding='utf-8'))

    def test_pass12_guard(self) -> None:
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
            for font in re.findall(r'Enum\\.Font\\.(\\w+)', body):
                self.assertTrue(font.startswith('BuilderSans'), font)
        self.assertEqual(art_body.count('TextScaled = true'), 1)
        all_body = art_body + cards_body + comp_body
        for token in ('"Facts rule"', '"Text box top"', '"Text box base"', '"Page title start"', '"Page title end"', '"Ability pill top"', '"Bond track top"', '"Bond track base"', 'heading.TextStrokeColor3 = RARITY_BAR_INK', 'level = math.max(0, math.min(999, math.floor(level)))', '"Cinema rule"', '"Chip top"', '"Filter top"', 'if input.KeyCode == Enum.KeyCode.Escape then\n\t\tdetailGirlId = nil', 'if detailTitle ~= nil then', 'if detail and detail.Visible and detailGirlId ~= nil and (type(detailGirlId) == "string"', 'if not (type(girl.id) == "string" or (type(girl.id) == "number" and girl.id == girl.id', 'local printId = string.gsub(tostring(girlId), "%c+", " ")', '"Back drop top"', '"Back inset foot"'):
            self.assertIn(token, all_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f'test_card_pass12_round{n:02d}.py').exists(), n)


if __name__ == "__main__":
    unittest.main(verbosity=2)
