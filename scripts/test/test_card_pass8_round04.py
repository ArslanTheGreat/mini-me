"""Pass 8 round 4: the rarity plate gets a quiet neutral lower lip."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass8Round04(unittest.TestCase):
    def test_rarity_lip(self) -> None:
        body = src()
        clean = (
            '\tlocal rarityLip = frame(root, "Rarity lip", UDim2.fromOffset(6, 103), UDim2.fromOffset(84, 1), FRAME_RIM)\n'
            '\trarityLip.BackgroundTransparency = 0.6\n'
            '\trarityLip.ZIndex = 4'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("rarityEdge.ZIndex = 2"), body.index(clean))
        self.assertLess(body.index(clean), body.index("-- 2c. the framed text box"))
        self.assertEqual(body.count('"Rarity lip"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
