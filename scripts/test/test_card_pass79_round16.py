"""No layout, size, colour or font change: card geometry constants, fonts and helper sizes stay as pinned."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT, ROSTER, ART, MAP_ART, CLIENT, SERVER, COMP, TRUTH, MAP_TRUTH,
    GROUND_SERVER, AUDIT, REPORT, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, ASSETS, MAP_ASSETS,
    read, load_audit, audit_result, json_run, roster_look_rows, expected_look)


class T(unittest.TestCase):
    def test_round16(self) -> None:
        load_audit(self)
        art = read(ART)
        client = read(CLIENT)
        for token in ("CardArt.W = 132", "CardArt.H = 200", "CardArt.LINE_SIZE = 14",
                      "CardArt.NAME_SIZE = 16", "CardArt.NAME_MIN = 13",
                      "CardArt.NAME_SIZES = { 16, 14, 13 }",
                      "CardArt.HERO_NAME = { x = 10, y = 3, w = 84, h = 32 }",
                      "CardArt.HERO_RARITY = { x = 10, y = 35, w = 84, h = 15 }",
                      "CardArt.HERO_ABILITY = { x = 10, y = 52, w = 108, h = 15 }",
                      "CardArt.HERO_STATS = { x = 10, y = 67, w = 108, h = 15 }"):
            self.assertIn(token, art)
        for token in ('pageTitle.TextSize = 16', 'countLabel.TextSize = 12', 'pageHint.TextSize = 12',
                      'detailTitle.TextSize = 12', 'findPromptLabel.TextSize = 14',
                      'revealChip.TextSize = 14', 'cinemaLine.TextSize = 14'):
            self.assertIn(token, client)
        for body in (art, client):
            self.assertNotIn("TweenService", body)
            self.assertNotIn('Instance.new("UITextSizeConstraint")', body)
            for font in __import__("re").findall(r"Enum\.Font\.(\w+)", body):
                self.assertTrue(font.startswith("BuilderSans"), font)


if __name__ == "__main__":
    unittest.main(verbosity=2)
