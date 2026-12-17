"""Pass 8 round 2: the card face gets a neutral bottom base lip for distance depth."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass8Round02(unittest.TestCase):
    def test_frame_base_lip(self) -> None:
        body = src()
        clean = (
            '\tlocal frameBase = frame(root, "Frame base", UDim2.fromOffset(6, 136), UDim2.fromOffset(84, 1), FRAME_RIM)\n'
            '\tframeBase.BackgroundTransparency = 0.65\n'
            '\tframeBase.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("frameFoot.ZIndex = 2"), body.index(clean))
        self.assertLess(body.index(clean), body.index('local frameSide = frame(root, "Frame side"'))
        self.assertEqual(body.count('"Frame base"'), 1)
        self.assertEqual(body.count("TextScaled = true"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
