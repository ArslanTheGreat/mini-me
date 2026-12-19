"""Pass 30 round 08: Description top cap left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass30_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Description top cap left', """	local sentenceTopCapLeft = frame(sentenceBox, "Description top cap left", UDim2.fromScale(0.032, 0.034), UDim2.fromScale(0.012, 0.032), FRAME_RIM)
	sentenceTopCapLeft.BackgroundTransparency = 0.55
	sentenceTopCapLeft.ZIndex = 2""", 'sentenceTop.ZIndex = 2', 'local sentenceFoot = frame(sentenceBox, "Description foot"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
