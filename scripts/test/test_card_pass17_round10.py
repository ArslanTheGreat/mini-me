"""Pass 17 round 10: dark core inside the ability pill boosts the ability name contrast."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass17_pin import check_pin


class T(unittest.TestCase):
    def test_pill_core(self) -> None:
        check_pin(self, '"Pill core"',
            '\tlocal pillCore = frame(pill, "Pill core", UDim2.fromScale(0.02, 0.08), UDim2.fromScale(0.94, 0.84), INK)\n'
            '\tpillCore.BackgroundTransparency = 0.4\n'
            '\tpillCore.ZIndex = 4',
            'pillText.TextStrokeTransparency = 0.5', 'local pagePillEdge = frame(page, "Page pill edge"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
