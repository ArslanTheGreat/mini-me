"""Pass 9 round 14: the card title bar gets a dark base line under its rule."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass9Round14(unittest.TestCase):
    def test_title_base_line(self) -> None:
        body = src()
        clean = (
            '\tlocal titleBase = frame(root, "Title base", UDim2.fromOffset(6, 38), UDim2.fromOffset(84, 1), FRAME_INK)\n'
            '\ttitleBase.BackgroundTransparency = 0.55\n'
            '\ttitleBase.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("titleRule.ZIndex = 2"), body.index(clean))
        self.assertLess(body.index(clean), body.index("-- 2. the art window"))
        self.assertEqual(body.count('"Title base"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
