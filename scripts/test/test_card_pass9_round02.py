"""Pass 9 round 2: the card face bottom gets a dark hairline under the Frame base lip."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass9Round02(unittest.TestCase):
    def test_frame_base_edge(self) -> None:
        body = src()
        clean = (
            '\tlocal frameBaseEdge = frame(root, "Frame base edge", UDim2.fromOffset(6, 137), UDim2.fromOffset(84, 1), FRAME_INK)\n'
            '\tframeBaseEdge.BackgroundTransparency = 0.5\n'
            '\tframeBaseEdge.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("frameBase.ZIndex = 2"), body.index(clean))
        self.assertLess(body.index(clean), body.index('local frameSide = frame(root, "Frame side"'))
        self.assertEqual(body.count('"Frame base edge"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
