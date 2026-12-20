"""Status reports drift and currency guards passing"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass74_pin import *

class T(unittest.TestCase):
    def test_status_guards(self) -> None:
        doc_text(self)
        status_text(self)
        r = status_run()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("DRIFT GUARD OK", r.stdout)
        self.assertIn("CURRENCY GUARD OK", r.stdout)
        self.assertNotIn("DRIFT GUARD FAIL", r.stdout)
        self.assertNotIn("CURRENCY GUARD FAIL", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
