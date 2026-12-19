"""Pass 50 round 11: a missing girl that arrives late rebuilds the card list."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass50_pin import ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between, offsets, card_height


class T(unittest.TestCase):
    def test_missing_girl_rebuilds(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = between(src, "local function redraw()", "local function refresh()")
        for token in ("local key = table.concat(partyKey(), \",\")", "local wanted = partyKey()", "local valid = 0", "for _, id in ipairs(wanted) do if girlById(id) then valid += 1 end end", "if key ~= lastParty or #cards ~= valid or #cards == 0 then"):
            self.assertIn(token, block, token)


if __name__ == "__main__":
    unittest.main(verbosity=2)
