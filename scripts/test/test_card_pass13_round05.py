"""Pass 13 round 5: the heritage line sits fully above the page base line."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass13Round05(unittest.TestCase):
    def test_heritage_above_page_base(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\t\theritageLine.Position = UDim2.fromScale(0.09, 0.938)\n'
            '\t\theritageLine.Size = UDim2.fromScale(0.82, 0.044)\n'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('heritageLine.TextSize = CardArt.LINE_SIZE'), body.index(clean))
        self.assertLess(body.index(clean), body.index('\tend\n\treturn page'))
        self.assertEqual(body.count('heritageLine.Position'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
