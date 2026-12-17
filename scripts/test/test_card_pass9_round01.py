"""Pass 9 round 1: the billboard outer shadow gets a quiet stone edge against bright sky."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass9Round01(unittest.TestCase):
    def test_back_shadow_edge(self) -> None:
        body = src()
        clean = (
            '\tlocal backShadowEdge = Instance.new("UIStroke")\n'
            '\tbackShadowEdge.Name = "Back shadow edge"\n'
            '\tbackShadowEdge.Color = Color3.fromRGB(110, 103, 92)\n'
            '\tbackShadowEdge.Thickness = 1\n'
            '\tbackShadowEdge.Transparency = 0.85\n'
            '\tbackShadowEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border\n'
            '\tbackShadowEdge.Parent = backShadow'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("backShadowCorner.Parent = backShadow"), body.index(clean))
        self.assertLess(body.index(clean), body.index('local backDrop = Instance.new("Frame")'))
        self.assertEqual(body.count('"Back shadow edge"'), 1)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
