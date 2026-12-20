"""Status reports count mirror matching"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass74_pin import *

class T(unittest.TestCase):
    def test_status_count_mirror(self) -> None:
        doc_text(self)
        status_text(self)
        r = status_run()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertRegex(r.stdout, r"COUNT MIRROR real=\d+ readme=\d+ feed=\d+ OK")


if __name__ == "__main__":
    unittest.main(verbosity=2)
