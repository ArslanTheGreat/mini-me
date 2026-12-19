"""Pass 19 round 13: detail refresh only reopens a valid string or finite number id."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass19_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_detail_refresh_valid_id_guard(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'detailGirlId ~= nil and (type(detailGirlId) == "string"', '\tif detail and detail.Visible and detailGirlId ~= nil and (type(detailGirlId) == "string" or (type(detailGirlId) == "number" and detailGirlId == detailGirlId and detailGirlId ~= math.huge and detailGirlId ~= -math.huge)) then\n\t\topenDetail(detailGirlId)\n\tend', 'function refreshAllNow()\n', 'end\n\n-- Pass 90: the CARDS button is gone')


if __name__ == "__main__":
    unittest.main(verbosity=2)
