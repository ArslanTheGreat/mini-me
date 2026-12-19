"""Pass 58 round 18: ending the reveal flushes the deferred party-swap page refresh after the cinema closes."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import CLIENT, MAP_CLIENT, read, mirror, end_reveal_src, between

class T(unittest.TestCase):
    def test_end_reveal_flushes_deferred_refresh(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        end = end_reveal_src(src)
        flush = "if pendingPageRefresh then\n\t\tpendingPageRefresh = false\n\t\trefreshAllNow()\n\tend"
        self.assertIn(flush, end)
        self.assertLess(end.index("cinema.Visible = false"), end.index(flush))
        changed = between(src, "ChangedEv.OnClientEvent:Connect(function(fresh)", "RevealEv.OnClientEvent:Connect")
        self.assertLess(changed.index("state = fresh"), changed.index("refreshAllNow()"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
