"""Pass 19 round 18: announceCard cleans control characters from the printed id."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass19_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_announce_chip_print_id_cleanup(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'local printId = string.gsub', '\tlocal printId = string.gsub(tostring(girlId), "%c+", " ")\n\tif not string.find(printId, "%S") then\n\t\tprintId = "?"\n\tend\n\tprint("[Cards] " .. printId .. " ready, chip in the corner, nothing opened over the player")', '\trevealChip.Visible = not cinema.Visible\n', 'end\n\nlocal cinemaToken = 0')


if __name__ == "__main__":
    unittest.main(verbosity=2)
