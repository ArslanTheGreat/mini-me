"""Pass 12 round 18: announceCard cleans control characters from the printed id."""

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


class CardPass12Round18(unittest.TestCase):
    def test_chip_print_cleanup(self) -> None:
        body = src(CLIENT)
        clean = '\tlocal printId = string.gsub(tostring(girlId), "%c+", " ")\n\tprint("[Cards] " .. printId .. " ready, chip in the corner, nothing opened over the player")'
        self.assertIn(clean, body)
        self.assertLess(body.index('\trevealChip.Visible = not cinema.Visible\n'), body.index(clean))
        self.assertLess(body.index(clean), body.index('end\n\nlocal cinemaToken = 0'))
        self.assertEqual(body.count('local printId = string.gsub(tostring(girlId), "%c+", " ")'), 1)
        self.assertNotIn('tostring(girlId) .. " ready, chip', body)
        self.assertEqual(CLIENT.read_text(encoding='utf-8'), MAP_CLIENT.read_text(encoding='utf-8'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
