"""Pass 11 round 1: the billboard card back inset gets a quiet top line."""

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


class CardPass11Round01(unittest.TestCase):
    def test_back_inset_top(self) -> None:
        body = src(COMP)
        clean = (
            '\tlocal backInsetTop = Instance.new("Frame")\n'
            '\tbackInsetTop.Name = "Back inset top"\n'
            '\tbackInsetTop.AnchorPoint = Vector2.new(0.5, 0.5)\n'
            '\tbackInsetTop.Position = UDim2.fromScale(0.5, 0.05)\n'
            '\tbackInsetTop.Size = UDim2.fromScale(0.82, 0.018)\n'
            '\tbackInsetTop.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\n'
            '\tbackInsetTop.BackgroundTransparency = 0.78\n'
            '\tbackInsetTop.BorderSizePixel = 0\n'
            '\tbackInsetTop.ZIndex = 0\n'
            '\tbackInsetTop.Parent = backInset'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('backInsetEdge.Parent = backInset'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local holder = Instance.new("Frame")'))
        self.assertEqual(body.count('"Back inset top"'), 1)
        self.assertEqual(COMP.read_text(encoding="utf-8"), MAP_COMP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
