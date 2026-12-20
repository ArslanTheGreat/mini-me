"""Status prints open owner items"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass74_pin import *

class T(unittest.TestCase):
    def test_status_open_owner_items(self) -> None:
        doc_text(self)
        status_text(self)
        r = status_run()
        out = r.stdout
        for token in ("Save.hydrate", "HG_TalkOpen", "HUD toast 16", "server 14", "Studio Play", "OPEN OWNER ITEM"):
            self.assertIn(token, out, token)
        self.assertGreaterEqual(out.count("OPEN OWNER ITEM"), 4)


if __name__ == "__main__":
    unittest.main(verbosity=2)
