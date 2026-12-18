"""Pass 27 round 20: Chip control fallback guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass27_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '-- pass 27: clean control bytes before the fallback chip id visible check', '\t-- pass 27: clean control bytes before the fallback chip id visible check\n\tlocal chipDisplay = string.gsub(revealChip.Text, "%c+", " ")\n\tlocal chipRest = string.gsub(chipDisplay, "^New card:%s*", "")\n\tif not string.find(chipRest, "%S") or string.match(chipRest, "^%-%s*tap$") then\n\t\trevealChip.Text = "New card: ?  -  tap"\n\tend', '\tif string.find(revealChip.Text, "%c") then', '\tlocal chipViewW = (workspace.CurrentCamera and workspace.CurrentCamera.ViewportSize.X) or 320')


    def test_pass27_guard(self) -> None:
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
        for token in ['Facts plate rail left', 'Facts plate rail right', 'Heritage plate rail left', 'Heritage plate rail right', 'Page pill rail left', 'Page pill rail right', 'Page rank corner top left', 'Page rank corner top right', 'Page rank corner bottom left', 'Page rank corner bottom right', 'Page stat corner bottom left', 'Page stat corner bottom right', 'Bond line plate rail left', 'Bond line plate rail right', 'Detail rule cap left', 'Detail rule cap right', 'Detail rule bold cap left', 'Detail rule bold cap right', 'Reveal chip side rail right', '-- pass 27: clean control bytes before the fallback chip id visible check']:
            self.assertIn(token, all_body, token)
        for name in ['Facts plate rail left', 'Facts plate rail right', 'Heritage plate rail left', 'Heritage plate rail right', 'Page pill rail left', 'Page pill rail right', 'Page rank corner top left', 'Page rank corner top right', 'Page rank corner bottom left', 'Page rank corner bottom right', 'Page stat corner bottom left', 'Page stat corner bottom right', 'Bond line plate rail left', 'Bond line plate rail right', 'Detail rule cap left', 'Detail rule cap right', 'Detail rule bold cap left', 'Detail rule bold cap right', 'Reveal chip side rail right']:
            self.assertIn(name, all_body, name)
        for guard in ['Reveal chip side rail right', '-- pass 27: clean control bytes before the fallback chip id visible check']:
            self.assertIn(guard, all_body, guard)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass27_round{n:02d}.py").exists(), n)
        self.assertTrue((TESTS / "card_pass27_pin.py").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
