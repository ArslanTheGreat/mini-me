"""Pass 58 round 17: a state change from a party swap while the reveal is open defers the page refresh."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import CLIENT, MAP_CLIENT, read, mirror, refresh_src

class T(unittest.TestCase):
    def test_party_swap_refresh_defers_under_cinema(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("local pendingPageRefresh = false", src)
        refresh = refresh_src(src)
        guard = "if cinema and cinema.Visible then\n\t\tpendingPageRefresh = true\n\t\treturn\n\tend"
        self.assertIn(guard, refresh)
        self.assertLess(refresh.index(guard), refresh.index("local ok, fresh = pcall(function()"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
