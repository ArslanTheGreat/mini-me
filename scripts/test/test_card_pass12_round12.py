"""Pass 12 round 12: the reveal chip gets a quiet top highlight."""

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


class CardPass12Round12(unittest.TestCase):
    def test_reveal_chip_top_highlight(self) -> None:
        body = src(CLIENT)
        clean = 'local chipTop = Instance.new("Frame")\nchipTop.Name = "Chip top"\nchipTop.Position = UDim2.fromScale(0.06, 0.08)\nchipTop.Size = UDim2.fromScale(0.88, 0.03)\nchipTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\nchipTop.BackgroundTransparency = 0.7\nchipTop.BorderSizePixel = 0\nchipTop.ZIndex = 40\nchipTop.Parent = revealChip'
        self.assertIn(clean, body)
        self.assertLess(body.index('chipStroke.Parent = revealChip\n'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local pendingGirl = nil'))
        self.assertEqual(body.count('Chip top'), 1)
        self.assertEqual(CLIENT.read_text(encoding='utf-8'), MAP_CLIENT.read_text(encoding='utf-8'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
