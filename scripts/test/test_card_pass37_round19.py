"""Pass 37 round 19: Edge mount base cap left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass37_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Edge mount base cap left', 'Edge mount base cap left', 'edgeMountBase.Parent = edgeMount', 'local edgeMountFoot = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
