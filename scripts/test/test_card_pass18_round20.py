"""Pass 18 round 20: stone bar inside the companion back medallion plus the pass 18 guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass18_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / "scripts" / "test"


class T(unittest.TestCase):
    def test_back_medallion_bar(self) -> None:
        check_pin(self, COMP, MAP_COMP, '"Back medallion bar"',
            '\tlocal backMedallionBar = Instance.new("Frame")\n\tbackMedallionBar.Name = "Back medallion bar"\n\tbackMedallionBar.AnchorPoint = Vector2.new(0.5, 0.5)\n\tbackMedallionBar.Position = UDim2.fromScale(0.5, 0.5)\n\tbackMedallionBar.Size = UDim2.fromScale(0.55, 0.08)\n\tbackMedallionBar.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\tbackMedallionBar.BackgroundTransparency = 0.3\n\tbackMedallionBar.BorderSizePixel = 0\n\tbackMedallionBar.ZIndex = 0\n\tbackMedallionBar.Parent = backMedallion\n',
            'backMedallionRing.Parent = backMedallion', 'for _, bracket in ipairs({')

    def test_pass18_guard(self) -> None:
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
        tokens = ('"Name plate"', '"Title edge"', '"Name bar"', '"Title foot"', '"Art header"',
                  '"Art foot band"', '"Token backing"', '"Tier plate"', '"Rarity strap"', '"Tier underline"',
                  '"Ability rule bold"', '"Stat underline"', '"Frame base bar"', '"Page title strap"',
                  '"Page title band"', '"Page pill lead"', '"Description strap"', '"Page facts rule"',
                  '"Bond band"', '"Page base bar"', '"Name ink plate"', '"Tier ink plate"', '"Ability plate"',
                  '"Stat plate"', '"Rank badge back"', '"Page title core"', '"Pill core"', '"Sentence plate"',
                  '"Facts plate"', '"Bond line plate"', '"Heritage plate"', '"Heritage rule bright"',
                  '"Mount bracket"', '"Lead cap"', '"Lead foot"', '"Header line bold"', '"Filter mark"',
                  '"Binder band"', '"Mount lip"', '"Mount foot"', '"Detail title plate"', '"Detail rule bold"',
                  '"Detail mount bracket"', '"Detail foot band"', '"Detail top band"', '"Reveal mount bracket"',
                  '"Reveal top band"', '"Reveal name plate"', '"Reveal line plate"', '"Back medallion"',
                  '"Back medallion ring"', '"Back medallion bar"', "local cardsOn = false")
        all_body = art_body + cards_body + comp_body
        for token in tokens:
            self.assertIn(token, all_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass18_round{n:02d}.py").exists(), n)


if __name__ == "__main__":
    unittest.main(verbosity=2)
