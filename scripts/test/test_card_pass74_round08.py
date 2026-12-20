"""Default run includes a lane pair byte-identical check"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass74_pin import *

class T(unittest.TestCase):
    def test_default_run_pair_check_test(self) -> None:
        doc_text(self)
        wrapper_text(self)
        tests = sorted((Path(__file__).resolve().parent).glob("test_card_pass74_*.py"))
        sources = "".join(read(p) for p in tests)
        self.assertIn("mirror_pairs", sources)
        self.assertTrue(any("all_lane_pairs_byte_identical" in read(p) for p in tests))


if __name__ == "__main__":
    unittest.main(verbosity=2)
