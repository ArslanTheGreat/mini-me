"""Pass 12 round 16: detail refresh only reopens for a valid string or finite number id."""

from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"
TESTS = ROOT / "scripts" / "test"


def src(path=CLIENT):
    return path.read_text(encoding="utf-8")


class CardPass12Round16(unittest.TestCase):
    def test_detail_refresh_valid_id(self) -> None:
        body = src(CLIENT)
        clean = '\tif detail and detail.Visible and detailGirlId ~= nil and (type(detailGirlId) == "string" or (type(detailGirlId) == "number" and detailGirlId == detailGirlId and detailGirlId ~= math.huge and detailGirlId ~= -math.huge)) then\n\t\topenDetail(detailGirlId)\n\tend'
        self.assertIn(clean, body)
        self.assertEqual(body.count('detailGirlId ~= nil and (type(detailGirlId) == "string"'), 1)
        self.assertLess(body.index('function refreshAllNow()'), body.index(clean))
        self.assertEqual(body.count('detailGirlId ~= nil and (type(detailGirlId) == "string"'), 1)
        self.assertEqual(CLIENT.read_text(encoding='utf-8'), MAP_CLIENT.read_text(encoding='utf-8'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
