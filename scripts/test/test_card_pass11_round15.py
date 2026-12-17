"""Pass 11 round 15: the billboard back drop gets a quiet base line."""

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


class CardPass11Round15(unittest.TestCase):
    def test_back_drop_base(self) -> None:
        body = src(COMP)
        clean = (
            '\tlocal backDropBase = Instance.new("Frame")\n'
            '\tbackDropBase.Name = "Back drop base"\n'
            '\tbackDropBase.AnchorPoint = Vector2.new(0.5, 0.5)\n'
            '\tbackDropBase.Position = UDim2.fromScale(0.5, 0.94)\n'
            '\tbackDropBase.Size = UDim2.fromScale(0.82, 0.02)\n'
            '\tbackDropBase.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\n'
            '\tbackDropBase.BackgroundTransparency = 0.85\n'
            '\tbackDropBase.BorderSizePixel = 0\n'
            '\tbackDropBase.ZIndex = 0\n'
            '\tbackDropBase.Parent = backDrop'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('backDropEdge.Parent = backDrop'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local back = Instance.new("Frame")'))
        self.assertEqual(body.count('"Back drop base"'), 1)
        self.assertEqual(COMP.read_text(encoding="utf-8"), MAP_COMP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
