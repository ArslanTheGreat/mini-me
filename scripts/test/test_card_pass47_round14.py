"""Pass 47 round 14: Server snapshot restores the saved met list and party order after rejoin."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass47_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_server_snapshot_rejoin(self):
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        self.assertIn("function Cards.snapshot(player)", src)
        block = src[src.index("function Cards.snapshot(player)"):src.index("function Cards.state(player)") if src.index("function Cards.snapshot(player)") < src.index("function Cards.state(player)") else len(src)]
        for token in ("local s = of(player)", "local met = {}", "table.insert(met, g.id)", "party = table.clone(s.party)", "bond = table.clone(s.bond)", "revealed = table.clone(s.revealed)"):
            self.assertIn(token, block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
