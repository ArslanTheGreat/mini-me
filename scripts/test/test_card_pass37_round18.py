"""Pass 37 round 18: Sentence plate rail cap bottom right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass37_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Sentence plate rail cap bottom right', '\tlocal sentencePlateRailCapBottomRight = frame(sentencePlate, "Sentence plate rail cap bottom right", UDim2.fromScale(0.970, 0.88), UDim2.fromScale(0.018, 0.03), FRAME_RIM)\n\tsentencePlateRailCapBottomRight.BackgroundTransparency = 0.55\n\tsentencePlateRailCapBottomRight.ZIndex = 4', 'local sentencePlateRailRight = frame(sentencePlate, "Sentence plate rail right"', 'local sentenceRaw = type(g.ability)')


if __name__ == "__main__":
    unittest.main(verbosity=2)
