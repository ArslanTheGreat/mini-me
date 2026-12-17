"""Pass 12 round 3: the card text box gets a quiet lower inner line."""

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


class CardPass12Round03(unittest.TestCase):
    def test_text_box_base_line(self) -> None:
        body = src(ART)
        clean = '\tlocal textBoxBase = frame(root, "Text box base", UDim2.fromOffset(6, 133), UDim2.fromOffset(84, 1), FRAME_INK)\n\ttextBoxBase.BackgroundTransparency = 0.55\n\ttextBoxBase.ZIndex = 2'
        self.assertIn(clean, body)
        self.assertLess(body.index('\ttextBoxTop.ZIndex = 2\n'), body.index(clean))
        self.assertLess(body.index(clean), body.index('\tlocal textRule = frame(root, "Text rule",'))
        self.assertEqual(body.count('Text box base'), 1)
        self.assertLess(body.index('textBoxTop.ZIndex = 2'), body.index(clean))
        self.assertEqual(ART.read_text(encoding='utf-8'), MAP_ART.read_text(encoding='utf-8'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
