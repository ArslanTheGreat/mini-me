"""Pass 60 round 02: queued second find is promoted before the deferred page refresh draws."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import *

class T(unittest.TestCase):
    def test_promote_before_deferred_refresh(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        end = end_reveal_src(src)
        self.assertLess(end.index("announceCard(nextId)"), end.index("if pendingPageRefresh then"))
        self.assertIn("pendingPageRefresh = false\n\t\trefreshAllNow()", end)

if __name__ == "__main__":
    unittest.main(verbosity=2)
