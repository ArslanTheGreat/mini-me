"""Pass 21 round 6: Rarity divider line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass21_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Rarity divider"', '\tlocal rarityDivider = frame(root, "Rarity divider", UDim2.fromOffset(68, 94), UDim2.fromOffset(1, 8), FRAME_INK)\n\trarityDivider.BackgroundTransparency = 0.55\n\trarityDivider.ZIndex = 4\n', '\tlocal rankTick = frame(root, "Rank tick"', '\tlocal rankBadge = line(root, "Rank"')
