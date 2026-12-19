"""Card audit pass 42 round 17: server push rejects bad players and guards attribute writes."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass42_pin import SERVER, MAP_SERVER, read


class T(unittest.TestCase):
    def test_push_player_guard_and_pcall_attrs(self) -> None:
        for path in (SERVER, MAP_SERVER):
            with self.subTest(file=path.parent.parent.name):
                src = read(path)
                block = src[src.index("local function push(player)"):src.index("function Cards.state(player)")]
                self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\treturn\n\tend', block)
                self.assertIn("local okState, s = pcall(of, player)", block)
                self.assertIn("if not okState or type(s) ~= \"table\" then\n\t\treturn\n\tend", block)
                for token in (
                    "local function setAttr(name, value)",
                    "pcall(function()\n\t\t\tplayer:SetAttribute(name, value)\n\t\tend)",
                    'setAttr("Cards_party", table.concat(s.party, ","))',
                    'setAttr("Cards_active", s.party[1] or STARTER)',
                    'setAttr("Cards_bond_" .. g.id, finiteNumber(s.bond[g.id], 0))',
                    'setAttr("Cards_met_" .. g.id, s.met[g.id] and true or false)',
                    'setAttr("Cards_mode_" .. g.id, s.mode[g.id] == "card" and "card" or "card")',
                ):
                    self.assertIn(token, block, token)
                self.assertLess(block.index("local function setAttr(name, value)"), block.index('setAttr("Cards_party"'))
                self.assertLess(block.index('setAttr("Cards_party"'), block.index("if changedEvent then"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
