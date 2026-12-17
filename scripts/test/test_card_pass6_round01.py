"""Pass 6 round 1: the billboard Back drop gets a neutral 1 px rim for contrast against sky and stone."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src() -> str:
    return BETA.read_text(encoding="utf-8")


class CardPass6Round01(unittest.TestCase):
    def test_back_drop_edge(self) -> None:
        body = src()
        clean = (
            '\tlocal backDropEdge = Instance.new("UIStroke")\n'
            '\tbackDropEdge.Name = "Back drop edge"\n'
            '\tbackDropEdge.Color = Color3.fromRGB(110, 103, 92)\n'
            '\tbackDropEdge.Thickness = 1\n'
            '\tbackDropEdge.Transparency = 0.7\n'
            '\tbackDropEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border\n'
            '\tbackDropEdge.Parent = backDrop'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("backDropCorner.Parent = backDrop"), body.index("local backDropEdge ="))
        self.assertLess(body.index("backDropEdge.Parent = backDrop"), body.index('local back = Instance.new("Frame")'))
        self.assertEqual(body.count('"Back drop edge"'), 1)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
