"""Pass 25 round 20: Chip viewport width infinity guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass25_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'if chipViewW == math.huge then', '\tif chipViewW == math.huge then\n\t\tchipViewW = 320\n\tend\n\trevealChip.Size = UDim2.fromOffset(chipW, if chipViewW < 390 then 34 else 42)', '\tlocal chipW = math.max(140, math.min(220, chipViewW - 28))', '\trevealChip.Visible = not cinema.Visible')


    def test_pass25_guard(self) -> None:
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
        self.assertEqual(comp_body.count("local cardsOn = false"), 1)
        all_body = art_body + cards_body + comp_body
        for token in ['Name plate base corner left', 'Name plate base corner right', 'Text box base corner left', 'Text box base corner right', 'Description foot corner left', 'Description foot corner right', 'Page title corner left', 'Page title corner right', 'Rarity divider cap top', 'Rarity divider cap bottom', 'Edge mount corner bottom left', 'Edge mount corner bottom right', 'Detail title plate rail top', 'Detail title plate rail bottom', 'Reveal name plate rail left', 'Reveal name plate rail right', 'Reveal chip top rail', 'Reveal chip bottom rail', 'displayName = string.gsub(tostring(displayName), "%c+", " ")', 'if chipViewW == math.huge then']:
            self.assertIn(token, all_body, token)
        for name in ['Name plate base corner left', 'Name plate base corner right', 'Text box base corner left', 'Text box base corner right', 'Description foot corner left', 'Description foot corner right', 'Page title corner left', 'Page title corner right', 'Rarity divider cap top', 'Rarity divider cap bottom', 'Edge mount corner bottom left', 'Edge mount corner bottom right', 'Detail title plate rail top', 'Detail title plate rail bottom', 'Reveal name plate rail left', 'Reveal name plate rail right', 'Reveal chip top rail', 'Reveal chip bottom rail']:
            self.assertIn(name, all_body, name)
        for guard in ['displayName = string.gsub(tostring(displayName), "%c+", " ")', 'if chipViewW == math.huge then']:
            self.assertIn(guard, all_body, guard)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass25_round{n:02d}.py").exists(), n)
        self.assertTrue((TESTS / "card_pass25_pin.py").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
