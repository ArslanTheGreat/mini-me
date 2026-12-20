"""Open owner notes are reported only in docs and status"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass74_pin import *

class T(unittest.TestCase):
    def test_status_lists_open_owner_notes(self) -> None:
        doc_text(self)
        handoff = read(HANDOFF)
        current = read(CURRENT)
        for text in (handoff, current):
            self.assertIn("Save.hydrate", text)
            self.assertIn("HG_TalkOpen", text)
            self.assertIn("HUD toast 16", text)
        r = status_run()
        self.assertIn("reported only", r.stdout.lower())


if __name__ == "__main__":
    unittest.main(verbosity=2)
