"""Pass 77 round 16: handoff and current docs hold the exact check, install and verify commands in order."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import *

class T(unittest.TestCase):
    def test_docs_commands(self) -> None:
        for path in (HANDOFF, CURRENT):
            text = read(path)
            check = "python3 scripts/test/card_art_check.py <folder>"
            install = "python3 scripts/test/card_art_install.py <folder> --apply"
            dry = "python3 scripts/test/card_art_install.py <folder>"
            verify = "python3 scripts/test/card_lane_status.py"
            for token in (check, install, dry, verify):
                self.assertIn(token, text, f"{path.name} missing {token}")
            self.assertLess(text.index(check), text.index(install), f"{path.name} check must come before install")
            self.assertLess(text.index(install), text.index(verify), f"{path.name} install must come before verify")
            self.assertIn("projects/hidden-gems/assets/card-art/", text, f"{path.name} must name the map folder")

if __name__ == "__main__":
    unittest.main(verbosity=2)
