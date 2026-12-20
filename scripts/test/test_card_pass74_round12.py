"""Pass doc lists orphan files added to default run"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass74_pin import *

class T(unittest.TestCase):
    def test_doc_lists_orphans_added(self) -> None:
        doc = doc_text(self)
        sec = doc.split("Target 2", 1)[1] if "Target 2" in doc else ""
        for name in ("card_pass68_guard.py", "card_pass73_e2e.py"):
            self.assertIn(name, sec, name)
        self.assertIn("test_card_pass74_lane_collected.py", sec)
        self.assertIn("default run", sec.lower())


if __name__ == "__main__":
    unittest.main(verbosity=2)
