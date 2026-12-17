"""Pass 6 round 14: the card frame gets a static top inner bevel line."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass6Round14(unittest.TestCase):
    def test_frame_top_bevel(self) -> None:
        body = src()
        clean = (
            '\tlocal frameTop = frame(root, "Frame top", UDim2.fromOffset(2, 2), UDim2.fromOffset(92, 1), FRAME_RIM)\n'
            '\tframeTop.BackgroundTransparency = 0.7\n'
            '\tframeTop.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("frameSide.ZIndex = 2"), body.index("local frameTop ="))
        self.assertLess(body.index(clean), body.index("-- 2d. one static 1 px shine line"))
        self.assertEqual(body.count('"Frame top"'), 1)
        self.assertEqual(body.count("TextScaled = true"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
