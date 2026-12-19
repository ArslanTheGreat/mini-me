"""Pass 16 round 19: bold stone band across the middle of the bond track."""
from __future__ import annotations
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass16_pin import check_pin


class CardPass16Round19(unittest.TestCase):
    def test_bond_band(self) -> None:
        check_pin(
            self, "Bond band",
            '\tlocal bondBand = frame(bondTrack, "Bond band", UDim2.fromScale(0.04, 0.34), UDim2.fromScale(0.92, 0.32), Color3.fromRGB(186, 176, 158))\n'
            '\tbondBand.BackgroundTransparency = 0.55\n'
            '\tbondBand.ZIndex = 4',
            'bondTrackLip.ZIndex = 4', 'local bondFill = frame(bondTrack',
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
