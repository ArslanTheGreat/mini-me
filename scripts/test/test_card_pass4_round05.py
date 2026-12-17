"""Pass 4 round 5: a short rank-colour foot closes the rarity band at the bottom of the face."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass4Round05(unittest.TestCase):
    def test_band_foot(self) -> None:
        body = src()
        self.assertIn("CardArt.BAND_FOOT = { x = 6, y = 134, w = 3, h = 1 }", body)
        self.assertIn('\tlocal bandFoot = frame(root, "Band foot", UDim2.fromOffset(CardArt.BAND_FOOT.x, CardArt.BAND_FOOT.y),', body)
        self.assertIn("\t\tUDim2.fromOffset(CardArt.BAND_FOOT.w, CardArt.BAND_FOOT.h), rank.colour)", body)
        self.assertIn("\tbandFoot.BackgroundTransparency = 0.45", body)
        self.assertIn("\tbandFoot.ZIndex = 4", body)
        self.assertLess(body.index("band.ZIndex = 3"), body.index('local bandFoot = frame(root, "Band foot"'))
        self.assertLess(body.index('local bandFoot = frame(root, "Band foot"'), body.index("-- 4. the shape token"))
        self.assertEqual(body.count('"Band foot"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
