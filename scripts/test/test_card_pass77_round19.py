"""Pass 77 round 19: contract doc names the map folder and the install command."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import *

class T(unittest.TestCase):
    def test_contract_map_and_install(self) -> None:
        doc = read(CONTRACT)
        self.assertIn("projects/hidden-gems-beta/assets/card-art/", doc)
        self.assertIn("projects/hidden-gems/assets/card-art/", doc)
        self.assertIn("python3 scripts/test/card_art_check.py <folder>", doc)
        self.assertIn("python3 scripts/test/card_art_install.py <folder>", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
