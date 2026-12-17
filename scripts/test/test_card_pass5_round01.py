"""Pass 5 round 1: a soft dark backing frame behind the billboard Card back lifts the card off bright world areas."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass5Round01(unittest.TestCase):
    def test_billboard_back_drop(self) -> None:
        body = src()
        self.assertIn('\tlocal backDrop = Instance.new("Frame")\n\tbackDrop.Name = "Back drop"', body)
        self.assertIn("\tbackDrop.AnchorPoint = Vector2.new(0.5, 0.5)", body)
        self.assertIn("\tbackDrop.Position = UDim2.fromScale(0.5, 0.5)", body)
        self.assertIn("\tbackDrop.Size = UDim2.fromScale(1.08, 1.08)", body)
        self.assertIn("\tbackDrop.BackgroundColor3 = Color3.fromRGB(12, 10, 14)", body)
        self.assertIn("\tbackDrop.BackgroundTransparency = 0.55", body)
        self.assertIn("\tbackDrop.ZIndex = 0", body)
        self.assertIn("\tbackDrop.Parent = gui", body)
        self.assertIn("\tbackDropCorner.CornerRadius = UDim.new(0.09, 0)", body)
        self.assertIn('\tlocal back = Instance.new("Frame")', body)
        self.assertLess(body.index('local backDrop = Instance.new("Frame")'), body.index('local back = Instance.new("Frame")'))
        self.assertLess(body.index("backDrop.Parent = gui"), body.index('local back = Instance.new("Frame")'))
        self.assertLess(body.index('back.Name = "Card back"'), body.index('holder.Name = "Card holder"'))
        self.assertEqual(body.count('"Back drop"'), 1)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
