"""Pass 10 round 12: the billboard outer shadow gets a quiet base line."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src(path=CLIENT):
    return path.read_text(encoding="utf-8")


class CardPass10Round12(unittest.TestCase):
    def test_back_shadow_base(self) -> None:
        body = src(COMP)
        clean = (
            '\tlocal backShadowBase = Instance.new("Frame")\n'
            '\tbackShadowBase.Name = "Back shadow base"\n'
            '\tbackShadowBase.AnchorPoint = Vector2.new(0.5, 0.5)\n'
            '\tbackShadowBase.Position = UDim2.fromScale(0.5, 0.92)\n'
            '\tbackShadowBase.Size = UDim2.fromScale(0.82, 0.02)\n'
            '\tbackShadowBase.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\n'
            '\tbackShadowBase.BackgroundTransparency = 0.82\n'
            '\tbackShadowBase.BorderSizePixel = 0\n'
            '\tbackShadowBase.ZIndex = 0\n'
            '\tbackShadowBase.Parent = backShadow'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('backShadowEdge.Parent = backShadow'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local backDrop = Instance.new("Frame")'))
        self.assertEqual(body.count('"Back shadow base"'), 1)
        self.assertEqual(COMP.read_text(encoding="utf-8"), MAP_COMP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
