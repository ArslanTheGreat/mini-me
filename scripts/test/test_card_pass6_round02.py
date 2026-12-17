"""Pass 6 round 2: the card frame gets a static right inner depth line beside the left band."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass6Round02(unittest.TestCase):
    def test_frame_side_line(self) -> None:
        body = src()
        clean = (
            '\tlocal frameSide = frame(root, "Frame side", UDim2.fromOffset(93, 6), UDim2.fromOffset(1, 128), FRAME_RIM)\n'
            '\tframeSide.BackgroundTransparency = 0.65\n'
            '\tframeSide.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("frameFoot.ZIndex = 2"), body.index("local frameSide ="))
        self.assertLess(body.index(clean), body.index("-- 2d. one static 1 px shine line"))
        self.assertEqual(body.count('"Frame side"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
