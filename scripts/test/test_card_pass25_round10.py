"""Pass 25 round 10: Rarity divider cap bottom."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass25_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Rarity divider cap bottom', '\tlocal rarityDividerCapBottom = frame(root, "Rarity divider cap bottom", UDim2.fromOffset(67, 102), UDim2.fromOffset(3, 1), FRAME_RIM)\n\trarityDividerCapBottom.BackgroundTransparency = 0.55\n\trarityDividerCapBottom.ZIndex = 4', '\trarityDividerCapTop.ZIndex = 4', '\tlocal rankBadge = line(root, "Rank"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
