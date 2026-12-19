"""Pass 50 round 18: server snapshot stays small valid and cloned after cleaning."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass50_pin import ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between, offsets, card_height


class T(unittest.TestCase):
    def test_snapshot_small_valid(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        block = between(src, "function Cards.snapshot(player)", "function Cards.state(player)")
        for token in ("local s = of(player)", "s.party = cleanPartyList(s.party, s.met)", "local cleanBond, cleanRevealed = {}, {}", "for _, g in ipairs(Roster.all) do", "s.bond = cleanBond", "s.revealed = cleanRevealed", "party = table.clone(s.party)", "bond = table.clone(s.bond)", "revealed = table.clone(s.revealed)"):
            self.assertIn(token, block, token)


if __name__ == "__main__":
    unittest.main(verbosity=2)
