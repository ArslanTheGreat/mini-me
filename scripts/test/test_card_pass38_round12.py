"""Pass 38 round 16: Sentence plate rail cap top right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass38_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Sentence plate rail cap top right', '\tlocal sentencePlateRailCapTopRight = frame(sentencePlate, "Sentence plate rail cap top right", UDim2.fromScale(0.970, 0.10), UDim2.fromScale(0.018, 0.03), FRAME_RIM)\n\tsentencePlateRailCapTopRight.BackgroundTransparency = 0.55\n\tsentencePlateRailCapTopRight.ZIndex = 4', 'local sentencePlateRailRight = frame(sentencePlate, "Sentence plate rail right"', 'local sentenceRaw = type(g.ability)')


if __name__ == "__main__":
    unittest.main(verbosity=2)
