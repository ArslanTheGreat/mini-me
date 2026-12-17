"""Pass 4 round 7: the billboard card back gets a quiet inset hairline that echoes the card frame."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass4Round07(unittest.TestCase):
    def test_card_back_inset(self) -> None:
        body = src()
        self.assertIn('\tlocal backInset = Instance.new("Frame")', body)
        self.assertIn('\tbackInset.Name = "Back inset"', body)
        self.assertIn("\tbackInset.AnchorPoint = Vector2.new(0.5, 0.5)", body)
        self.assertIn("\tbackInset.Position = UDim2.fromScale(0.5, 0.5)", body)
        self.assertIn("\tbackInset.Size = UDim2.fromScale(0.9, 0.92)", body)
        self.assertIn("\tbackInset.BackgroundTransparency = 1", body)
        self.assertIn("\tbackInset.BorderSizePixel = 0", body)
        self.assertIn("\tbackInset.ZIndex = 0", body)
        self.assertIn("\tbackInset.Parent = back", body)
        self.assertIn("\tbackInsetCorner.CornerRadius = UDim.new(0.07, 0)", body)
        self.assertIn("\tbackInsetCorner.Parent = backInset", body)
        self.assertIn("\tbackInsetEdge.Name = \"Back inset edge\"", body)
        self.assertIn("\tbackInsetEdge.Color = Color3.fromRGB(54, 47, 40)", body)
        self.assertIn("\tbackInsetEdge.Thickness = 1", body)
        self.assertIn("\tbackInsetEdge.Transparency = 0.5", body)
        self.assertIn("\tbackInsetEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border", body)
        self.assertIn("\tbackInsetEdge.Parent = backInset", body)
        self.assertLess(body.index("backEdge.Parent = back"), body.index("backInset.Parent = back"))
        self.assertLess(body.index("backInsetEdge.Parent = backInset"), body.index('holder.Name = "Card holder"'))
        self.assertEqual(body.count('"Back inset"'), 1)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
