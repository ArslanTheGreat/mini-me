"""One status command reports every lane pair"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass74_pin import *

class T(unittest.TestCase):
    def test_status_script_one_run_pairs(self) -> None:
        doc = doc_text(self)
        src = status_text(self)
        r = status_run()
        self.assertEqual(r.returncode, 0, r.stderr)
        for name, _, _, same in mirror_pairs():
            self.assertTrue(same)
            self.assertRegex(r.stdout, rf"PAIR {name}: (SAME|DIFF)")
            self.assertIn(f"PAIR {name}: SAME", r.stdout)
        self.assertIn("Target 1", doc)


if __name__ == "__main__":
    unittest.main(verbosity=2)
