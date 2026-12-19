"""Pass 17 round 14: dark back plate behind heritage text boosts heritage line contrast."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass17_pin import check_pin


class T(unittest.TestCase):
    def test_heritage_plate(self) -> None:
        check_pin(self, '"Heritage plate"',
            '\t\tlocal heritagePlate = frame(page, "Heritage plate", UDim2.fromScale(0.09, 0.935), UDim2.fromScale(0.82, 0.052), INK)\n'
            '\t\theritagePlate.BackgroundTransparency = 0.4\n'
            '\t\theritagePlate.ZIndex = 4',
            'heritageRule.ZIndex = 3', 'local heritageLine = text(page, "Heritage"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
