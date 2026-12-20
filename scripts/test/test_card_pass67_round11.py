"""Target 4 PlayerRemoving saves before clearing state so disconnect keeps the find."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import *

class T(unittest.TestCase):
    def test_disconnect_persist_before_clear(self) -> None:
        doc = report_text(self)
        server = read(SERVER)
        block = player_removing_src(server)
        self.assertIn("pcall(persist, player)", block)
        self.assertLess(block.index("pcall(persist, player)"), block.index("state[player] = nil"))
        self.assertLess(block.index("pcall(persist, player)"), block.index("findPrompts[player] = nil"))
        self.assertIn("disconnect right after a take", doc.lower())
        self.assertIn("persist before clearing", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
