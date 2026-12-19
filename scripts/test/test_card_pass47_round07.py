"""Pass 47 round 07: A rejected party reply does not replace the previous party state."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass47_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_party_reply_rejected_keeps_previous(self):
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertGreaterEqual(src.count("state.ok == false"), 3)
        self.assertIn("if type(state) == \"table\" and state.ok == false then\n\t\t\t\t\tstate = previousState\n\t\t\t\tend", src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
