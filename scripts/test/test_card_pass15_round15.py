"""Pass 15 round 15: the title bar gets a quiet rarity colour accent bar under the name for a richer layout."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass15Round15(unittest.TestCase):
    def test_title_accent(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal titleAccent = frame(root, "Title accent", UDim2.fromOffset(10, 34), UDim2.fromOffset(76, 2), rank.colour)\n'
            '\ttitleAccent.BackgroundTransparency = 0.5\n'
            '\ttitleAccent.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('titleLip.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- 2. the art window'))
        self.assertEqual(body.count('"Title accent"'), 1)
        self.assertEqual(body.count('TextScaled = true'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
