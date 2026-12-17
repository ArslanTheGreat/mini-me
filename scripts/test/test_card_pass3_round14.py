"""Pass 3 round 14: a short static rank-colour notch meets the rarity sheen, a quiet foil corner cue."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass3Round14(unittest.TestCase):
    def test_rarity_notch(self) -> None:
        body = src()
        self.assertIn("CardArt.SHINE_NOTCH = { x = 69, y = 100, w = 1, h = 4 }", body)
        self.assertIn('local notch = frame(root, "Rarity notch", UDim2.fromOffset(CardArt.SHINE_NOTCH.x, CardArt.SHINE_NOTCH.y),', body)
        self.assertIn("UDim2.fromOffset(CardArt.SHINE_NOTCH.w, CardArt.SHINE_NOTCH.h), rank.colour)", body)
        self.assertIn("notch.BackgroundTransparency = 0.55", body)
        self.assertIn("notch.ZIndex = 4", body)
        self.assertLess(body.index("sheen.ZIndex = 4"), body.index('local notch = frame(root, "Rarity notch"'))
        self.assertLess(body.index('local notch = frame(root, "Rarity notch"'), body.index("-- 3. the rarity edge band"))
        self.assertEqual(body.count('"Rarity shine"'), 1)
        self.assertEqual(body.count('"Rarity notch"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
