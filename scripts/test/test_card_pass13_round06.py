"""Pass 13 round 6: the card face title bar gets a visible left cap right of the rank band."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass13Round06(unittest.TestCase):
    def test_title_cap(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal titleCap = frame(root, "Title cap", UDim2.fromOffset(10, 7), UDim2.fromOffset(1, 29), FRAME_RIM)\n'
            '\ttitleCap.BackgroundTransparency = 0.6\n'
            '\ttitleCap.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('titleStart.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- 2. the art window'))
        self.assertEqual(body.count('"Title cap"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
