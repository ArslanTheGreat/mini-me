"""Pass 12 round 4: the ability sentence holds a fixed 12 px so a long sentence never shrinks."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass12Round04(unittest.TestCase):
    def test_sentence_fixed_size(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tsentence.TextScaled = false\n'
            '\tsentence.TextSize = CardArt.LINE_SIZE\n'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('sentence.ZIndex = 5'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local statStrip = frame(page'))
        self.assertEqual(body.count('sentence.TextScaled'), 1)
        self.assertEqual(body.count('TextScaled = true'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
