"""Pass 30 round 13: Description top cap right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass30_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Description top cap right', """	local sentenceTopCapRight = frame(sentenceBox, "Description top cap right", UDim2.fromScale(0.956, 0.034), UDim2.fromScale(0.012, 0.032), FRAME_RIM)
	sentenceTopCapRight.BackgroundTransparency = 0.7
	sentenceTopCapRight.ZIndex = 2""", 'sentenceTopCapLeft.ZIndex = 2', 'local sentenceFoot = frame(sentenceBox, "Description foot"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
