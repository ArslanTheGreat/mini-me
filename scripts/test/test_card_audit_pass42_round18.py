"""Card audit pass 42 round 18: server state, addBond, meet and setMode reject nil or bad players."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass42_pin import SERVER, MAP_SERVER, read


class T(unittest.TestCase):
    def test_public_server_players_guarded(self) -> None:
        for path in (SERVER, MAP_SERVER):
            with self.subTest(file=path.parent.parent.name):
                src = read(path)
                state = src[src.index("function Cards.state(player)"):src.index("-- Bond, the real one.")]
                self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") then', state)
                self.assertIn("return { girls = {}, party = {}, max = BOND_MAX, partyMax = PARTY_MAX, total = #Roster.all, counts = Roster.counts }", state)
                self.assertLess(state.index('if typeof(player) ~= "Instance"'), state.index("local s = of(player)"))
                bond = src[src.index("function Cards.addBond(player: Player, girlId: string, amount, source: string)"):src.index("function Cards.meet(player: Player, girlId: string)")]
                self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\treturn 0\n\tend', bond)
                self.assertLess(bond.index('if typeof(player) ~= "Instance"'), bond.index("local s = of(player)"))
                meet = src[src.index("function Cards.meet(player: Player, girlId: string)"):src.index("function Cards.setParty(player: Player, list)")]
                self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\treturn false\n\tend', meet)
                self.assertLess(meet.index('if typeof(player) ~= "Instance"'), meet.index("local s = of(player)"))
                mode = src[src.index("function Cards.setMode(player: Player, girlId: string, mode: string)"):src.index("-- ---------------------------------------------------------------- the world")]
                self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\treturn false, "No player."\n\tend', mode)
                self.assertLess(mode.index('if typeof(player) ~= "Instance"'), mode.index("local s = of(player)"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
