"""Pass 50 round 20: server push cleans party and attributes with no error."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass50_pin import ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between, offsets, card_height


class T(unittest.TestCase):
    def test_push_safe_attrs(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        block = between(src, "local function push(player)", "function Cards.snapshot(player)")
        for token in ("s.party = cleanPartyList(s.party, s.met)", "setAttr(\"Cards_party\", table.concat(s.party, \",\"))", "setAttr(\"Cards_bond_\" .. g.id, finiteNumber(s.bond[g.id], 0))", "setAttr(\"Cards_met_\" .. g.id, s.met[g.id] and true or false)", "setAttr(\"Cards_mode_\" .. g.id, s.mode[g.id] == \"card\" and \"card\" or \"card\")", "changedEvent:FireClient(player, Cards.state(player))"):
            self.assertIn(token, block, token)


if __name__ == "__main__":
    unittest.main(verbosity=2)
