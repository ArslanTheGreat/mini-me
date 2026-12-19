"""Pass 19 round 14: openDetail cleans state when the resolved row is not a table."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass19_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_detail_bad_row_cleanup(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'if detailTitle ~= nil then', '\tif type(row) ~= "table" then\n\t\tdetailGirlId = nil\n\t\tif detailTitle ~= nil then\n\t\t\tdetailTitle.Text = "CARD"\n\t\tend\n\t\tif detail then\n\t\t\tdetail.Visible = false\n\t\tend\n\t\tif detailCard then detailCard:ClearAllChildren() end\n\t\tif detailPage then detailPage:ClearAllChildren() end\n\t\treturn\n\tend', '\tlocal row = CardArt.byId[girl.id] or girl\n', '\tdetailGirlId = girl.id')


if __name__ == "__main__":
    unittest.main(verbosity=2)
