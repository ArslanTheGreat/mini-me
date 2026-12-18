"""Pass 37 round 17: Sentence plate rail cap bottom left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass37_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Sentence plate rail cap bottom left', '\tlocal sentencePlateRailCapBottomLeft = frame(sentencePlate, "Sentence plate rail cap bottom left", UDim2.fromScale(0.012, 0.88), UDim2.fromScale(0.018, 0.03), FRAME_RIM)\n\tsentencePlateRailCapBottomLeft.BackgroundTransparency = 0.55\n\tsentencePlateRailCapBottomLeft.ZIndex = 4', 'local sentencePlateRailRight = frame(sentencePlate, "Sentence plate rail right"', 'local sentenceRaw = type(g.ability)')


if __name__ == "__main__":
    unittest.main(verbosity=2)
