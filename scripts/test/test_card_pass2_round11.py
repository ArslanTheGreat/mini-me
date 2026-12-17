"""Pass 2 round 11: the art window gets a static cloth-to-ink gradient for depth under the portrait."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARD = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARD.read_text(encoding="utf-8")


class CardPass2Round11(unittest.TestCase):
    def test_art_depth_gradient(self) -> None:
        body = src()
        self.assertIn('local artGrad = Instance.new("UIGradient")', body)
        self.assertIn('artGrad.Name = "Art depth"', body)
        self.assertIn("artGrad.Color = ColorSequence.new(clothOf(g), INK)", body)
        self.assertIn("artGrad.Rotation = 90", body)
        self.assertIn("artGrad.Parent = art", body)
        self.assertLess(body.index("artGrad.Parent = art"), body.index("portrait(art, g)"))
        self.assertIn("art.ClipsDescendants = true", body)
        self.assertNotIn("TweenService", body)
        self.assertEqual(CARD.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
