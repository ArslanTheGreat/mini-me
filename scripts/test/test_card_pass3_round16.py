"""Pass 3 round 16: the token medallion gets an inner rank-colour ring inside its stone edge."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass3Round16(unittest.TestCase):
    def test_token_inner_ring(self) -> None:
        body = src()
        self.assertIn('\tlocal plateRing = frame(tokenPlate, "Plate ring", UDim2.fromOffset(2, 2), UDim2.fromOffset(10, 10), INK)', body)
        self.assertIn("plateRing.BackgroundTransparency = 1", body)
        self.assertIn("plateRing.ZIndex = 4", body)
        self.assertIn('local plateRingLine = Instance.new("UIStroke")', body)
        self.assertIn("plateRingLine.Color = rank.colour", body)
        self.assertIn("plateRingLine.Thickness = 1", body)
        self.assertIn("plateRingLine.Transparency = 0.65", body)
        self.assertIn("plateRingLine.ApplyStrokeMode = Enum.ApplyStrokeMode.Border", body)
        self.assertIn("plateRingLine.Parent = plateRing", body)
        self.assertLess(body.index("plateEdge.Parent = tokenPlate"), body.index("plateRingLine.Parent = plateRing"))
        self.assertLess(body.index("plateRingLine.Parent = plateRing"), body.index("token(root, rank.token, rank.colour)"))
        self.assertEqual(body.count('"Plate ring"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
