"""Pass 2 round 15: subtle static neutral gradient on the rarity strip ties it to the title bar."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARD = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARD.read_text(encoding="utf-8")


class CardPass2Round15(unittest.TestCase):
    def test_rarity_strip_gradient(self) -> None:
        body = src()
        self.assertIn('local rarityGrad = Instance.new("UIGradient")', body)
        self.assertIn('rarityGrad.Name = "Rarity bevel"', body)
        m = re.search(r'rarityGrad\.Color = ColorSequence\.new\(Color3\.fromRGB\((\d+), (\d+), (\d+)\), Color3\.fromRGB\((\d+), (\d+), (\d+)\)\)', body)
        self.assertIsNotNone(m)
        vals = [int(v) for v in m.groups()]
        for i in (0, 3):
            r, g, b = vals[i:i + 3]
            self.assertLessEqual(max(r, g, b) - min(r, g, b), 24, "neutral strip gradient")
        self.assertIn("rarityGrad.Rotation = 0", body)
        self.assertIn("rarityGrad.Parent = rarityStrip", body)
        self.assertLess(body.index("rarityGrad.Parent = rarityStrip"), body.index('local rarityEdge = frame(root, "Rarity edge"'))
        self.assertNotIn("TweenService", body)
        self.assertEqual(CARD.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
