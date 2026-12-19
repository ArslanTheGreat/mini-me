"""Pass 58 round 19: loading a saved party no longer grants ownership of the cards named in it."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import SERVER, MAP_SERVER, read, mirror, saved_src, STRICT_SAVED

class T(unittest.TestCase):
    def test_saved_party_does_not_grant_met(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        saved = saved_src(src)
        self.assertNotIn("c.met[id] = true", saved)
        self.assertIn(STRICT_SAVED, saved)
        self.assertIn("met[STARTER] = true", saved)

if __name__ == "__main__":
    unittest.main(verbosity=2)
