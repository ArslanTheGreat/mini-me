"""Pass 62 round 18: a locked tap never changes the party, detail or count."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass62_pin import *

class T(unittest.TestCase):
    def test_locked_no_side_effects(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = locked_handler_src(src)
        for banned in ("PartyFn", "refreshAllNow", "openDetail", "drawPageNow", "detail.Visible", "HG_openCards"):
            self.assertNotIn(banned, block)
        self.assertIn("return\n\t\t\t\t\tend", block)
        self.assertFalse("detail.Visible = true" in block)

if __name__ == "__main__":
    unittest.main(verbosity=2)
