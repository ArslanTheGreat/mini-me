"""Pass 12 round 2: the card text box gets a quiet top inner line."""

from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"
TESTS = ROOT / "scripts" / "test"


def src(path=CLIENT):
    return path.read_text(encoding="utf-8")


class CardPass12Round02(unittest.TestCase):
    def test_text_box_top_line(self) -> None:
        body = src(ART)
        clean = '\tlocal textBoxTop = frame(root, "Text box top", UDim2.fromOffset(6, 106), UDim2.fromOffset(84, 1), FRAME_RIM)\n\ttextBoxTop.BackgroundTransparency = 0.65\n\ttextBoxTop.ZIndex = 2'
        self.assertIn(clean, body)
        self.assertLess(body.index('\ttextBoxEdge.Parent = textBox\n'), body.index(clean))
        self.assertLess(body.index(clean), body.index('\tlocal textRule = frame(root, "Text rule",'))
        self.assertEqual(body.count('Text box top'), 1)
        self.assertLess(body.index(clean), body.index('local frameFoot = frame(root, "Frame foot"'))
        self.assertEqual(ART.read_text(encoding='utf-8'), MAP_ART.read_text(encoding='utf-8'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
