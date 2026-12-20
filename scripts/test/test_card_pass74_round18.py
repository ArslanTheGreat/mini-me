"""Count mirror matches after default-run additions"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass74_pin import *

class T(unittest.TestCase):
    def test_count_mirror_after_added_tests(self) -> None:
        doc_text(self)
        status_text(self)
        r = status_run()
        self.assertEqual(r.returncode, 0, r.stderr)
        import re
        m = re.search(r"COUNT MIRROR real=(\d+) readme=(\d+) feed=(\d+) OK", r.stdout)
        self.assertIsNotNone(m)
        self.assertEqual(m.group(1), m.group(2))
        self.assertEqual(m.group(1), m.group(3))


if __name__ == "__main__":
    unittest.main(verbosity=2)
