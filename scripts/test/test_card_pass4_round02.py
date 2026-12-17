"""Pass 4 round 2: a static neutral top edge line on the art window gives the picture a recessed frame."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass4Round02(unittest.TestCase):
    def test_art_top_edge(self) -> None:
        body = src()
        self.assertIn('\tlocal artTop = frame(root, "Art top", UDim2.fromOffset(CardArt.PICTURE.x, CardArt.PICTURE.y),', body)
        self.assertIn("\t\tUDim2.fromOffset(CardArt.PICTURE.w, 1), FRAME_RIM)", body)
        self.assertIn("\tartTop.BackgroundTransparency = 0.55", body)
        self.assertIn("\tartTop.ZIndex = 3", body)
        self.assertLess(body.index("artFloor.ZIndex = 3"), body.index('local artTop = frame(root, "Art top"'))
        self.assertLess(body.index('local artTop = frame(root, "Art top"'), body.index("-- 2b. the rarity strip"))
        self.assertEqual(body.count('"Art top"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
