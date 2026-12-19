"""Card audit pass 41 round 19: server setParty rejects nil or bad player before reading state."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass41_pin import SERVER, MAP_SERVER, read


class T(unittest.TestCase):
    def test_set_party_player_guard(self) -> None:
        for path in (MAP_SERVER, SERVER):
            with self.subTest(file=path.name):
                src = read(path)
                block = src[src.index("function Cards.setParty(player: Player, list)"):src.index("function Cards.setMode(player: Player, girlId: string, mode: string)")]
                guard = 'if typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\treturn false, "No player."\n\tend'
                self.assertIn(guard, block)
                self.assertLess(block.index(guard), block.index("local s = of(player)"))
                self.assertIn("persist(player)", block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
