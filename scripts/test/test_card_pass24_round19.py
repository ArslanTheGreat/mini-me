"""Pass 24 round 19: Chip placement position guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass24_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'local px = gui.AbsolutePosition.X', '\tlocal px = gui.AbsolutePosition.X\n\tlocal py = gui.AbsolutePosition.Y\n\tif px ~= px or px == math.huge or px == -math.huge then\n\t\tpx = 0\n\tend\n\tif py ~= py or py == math.huge or py == -math.huge then\n\t\tpy = 0\n\tend', '\tif w ~= w or w == math.huge or w == -math.huge then\n\t\tw = 390\n\tend', '\tif w > 0 and w < 390 then')


if __name__ == "__main__":
    unittest.main(verbosity=2)
