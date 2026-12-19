"""Pass 60 round 01: ending a reveal promotes a second find queued behind the first."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import *

class T(unittest.TestCase):
    def test_end_reveal_promotes_queued_second_find(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        end = end_reveal_src(src)
        block = "if pendingGirl == nil and #pendingAfter > 0 then\n\t\tlocal nextId = table.remove(pendingAfter, 1)\n\t\tannounceCard(nextId)\n\tend"
        self.assertIn(block, end)
        self.assertLess(end.index("syncRevealChip()"), end.index(block))

if __name__ == "__main__":
    unittest.main(verbosity=2)
