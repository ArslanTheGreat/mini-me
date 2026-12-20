"""Status command writes no lane files"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass74_pin import *

class T(unittest.TestCase):
    def test_status_does_not_write_lane_files(self) -> None:
        doc_text(self)
        before = {name: (a.read_bytes(), b.read_bytes()) for name, a, b in LANE_PAIRS}
        r = status_run()
        self.assertEqual(r.returncode, 0, r.stderr)
        after = {name: (a.read_bytes(), b.read_bytes()) for name, a, b in LANE_PAIRS}
        self.assertEqual(before, after)
        src = status_text(self)
        self.assertNotIn("write_text", src)
        self.assertNotIn("write_bytes", src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
