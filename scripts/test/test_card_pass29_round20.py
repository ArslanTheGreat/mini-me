"""Pass 29 round 20: Prints blank fallback guard and pass 29 guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / "scripts" / "test"


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'if not string.find(printId, "%S") then', """\tlocal printId = string.gsub(tostring(girlId), "%c+", " ")
\tif not string.find(printId, "%S") then
\t\tprintId = "?"
\tend""", 'revealChip.Visible = not cinema.Visible', 'print("[Cards] " .. printId')


    def test_pass29_guard(self) -> None:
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
        for token in ['Edge mount rail top', 'Mount foot line', 'Detail foot band cap left', 'Detail foot band cap right', 'Detail title plate corner top left', 'Detail title plate corner top right', 'Detail title plate corner bottom left', 'Detail title plate corner bottom right', 'Reveal name plate corner top left', 'Reveal name plate corner top right', 'Reveal name plate corner bottom left', 'Reveal name plate corner bottom right', 'Reveal chip corner top left', 'Reveal chip corner top right', 'Reveal chip corner bottom left', 'Reveal chip corner bottom right', 'Page base cap left', 'Page base cap right', 'Page stat lip cap left', 'Page stat lip cap right', 'Page title lip cap left', 'Page title lip cap right', 'if not string.find(printId, "%S") then']:
            self.assertIn(token, all_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass29_round{n:02d}.py").exists(), n)
        self.assertTrue((TESTS / "card_pass29_pin.py").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
