"""Pass 14 round 8: the NOT MET tag gets a quiet dark plate so it reads over bright cloth art at 320 px."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass14Round08(unittest.TestCase):
    def test_tag_plate(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\t\tlocal tagPlate = frame(veil, "Tag plate", UDim2.fromOffset(22, 48), UDim2.fromOffset(52, 16), INK)\n'
            '\t\ttagPlate.BackgroundTransparency = 0.45\n'
            '\t\ttagPlate.ZIndex = 8'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('veil.ZIndex = 7'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local tag = line(veil, "Tag"'))
        self.assertEqual(body.count('"Tag plate"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
