"""Pass 30 round 14: Description foot caps left and right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass30_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Description foot cap left', """	local sentenceFootCapLeft = frame(sentenceBox, "Description foot cap left", UDim2.fromScale(0.032, 0.932), UDim2.fromScale(0.012, 0.056), FRAME_RIM)
	sentenceFootCapLeft.BackgroundTransparency = 0.55
	sentenceFootCapLeft.ZIndex = 2
	local sentenceFootCapRight = frame(sentenceBox, "Description foot cap right", UDim2.fromScale(0.956, 0.932), UDim2.fromScale(0.012, 0.056), FRAME_RIM)
	sentenceFootCapRight.BackgroundTransparency = 0.7
	sentenceFootCapRight.ZIndex = 2""", 'sentenceFoot.ZIndex = 2', 'local sentenceFootInner = frame(sentenceBox, "Description foot inner"')
        body = ART.read_text(encoding="utf-8")
        self.assertEqual(body.count("Description foot cap right"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
