"""Pass 5 round 20: collection filters rebind to a new camera and the pass 5 guard."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CARDS = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CARDS = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"
TESTS = ROOT / "scripts" / "test"


def art() -> str:
    return ART.read_text(encoding="utf-8")


def cards() -> str:
    return CARDS.read_text(encoding="utf-8")


class CardPass5Round20(unittest.TestCase):
    def test_camera_rebind(self) -> None:
        body = cards()
        block = body[body.index("local boundCamera = nil"):body.index("task.spawn(function()\n\tbindCamera()")]
        self.assertIn("\tboundCamera = camera", block)
        self.assertIn("\tif viewportConn then\n\t\tviewportConn:Disconnect()\n\t\tviewportConn = nil\n\tend", block)
        self.assertIn('\t\tviewportConn = camera:GetPropertyChangedSignal("ViewportSize"):Connect(layoutFilters)', block)
        self.assertIn("\t\tlayoutFilters()", block)
        self.assertIn("workspace:GetPropertyChangedSignal(\"CurrentCamera\"):Connect(bindCamera)", body)
        self.assertIn("bindCamera()", body)

    def test_pass5_guard(self) -> None:
        art_body = art()
        cards_body = cards()
        comp_body = COMP.read_text(encoding="utf-8")
        for beta, mapped in ((ART, MAP_ART), (CARDS, MAP_CARDS), (COMP, MAP_COMP)):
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
        for token in ("Back drop", "bondFraction", "revealName", "chipName", "fitSlots", "scrollH", "maxWidth", "bindCamera"):
            self.assertIn(token, art_body + cards_body + comp_body, token)
        for n in range(1, 21):
            self.assertTrue((TESTS / f"test_card_pass5_round{n:02d}.py").exists(), n)


if __name__ == "__main__":
    unittest.main(verbosity=2)
