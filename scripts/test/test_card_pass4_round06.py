"""Pass 4 round 6: the billboard card back gets a thin neutral stone edge so it reads against bright sky."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass4Round06(unittest.TestCase):
    def test_card_back_edge(self) -> None:
        body = src()
        self.assertIn('\tlocal backEdge = Instance.new("UIStroke")', body)
        self.assertIn('\tbackEdge.Name = "Back edge"', body)
        self.assertIn("\tbackEdge.Color = Color3.fromRGB(110, 103, 92)", body)
        self.assertIn("\tbackEdge.Thickness = 1", body)
        self.assertIn("\tbackEdge.Transparency = 0.6", body)
        self.assertIn("\tbackEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border", body)
        self.assertIn("\tbackEdge.Parent = back", body)
        self.assertLess(body.index("backCorner.Parent = back"), body.index("backEdge.Parent = back"))
        self.assertLess(body.index("backEdge.Parent = back"), body.index('holder.Name = "Card holder"'))
        self.assertEqual(body.count('"Back edge"'), 1)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
