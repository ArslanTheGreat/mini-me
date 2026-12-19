"""Pass 13 round 3: the page ability pill name gets a dark stroke over the cloth tint."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass13Round03(unittest.TestCase):
    def test_pill_text_stroke(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tpillText.TextStrokeColor3 = TITLE_BAR_INK\n'
            '\tpillText.TextStrokeTransparency = 0.5\n'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('pillText.TextSize = CardArt.LINE_SIZE'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local pageRank = frame(page'))
        self.assertEqual(body.count('pillText.TextStrokeColor3'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
