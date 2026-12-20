"""Status summary prints clear OK or FAIL and exits nonzero on mismatch"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass74_pin import *

class T(unittest.TestCase):
    def test_status_summary_ok_and_fail(self) -> None:
        doc_text(self)
        status_text(self)
        r = status_run()
        lines = [l for l in r.stdout.splitlines() if l.strip()]
        self.assertTrue(lines[-1].startswith("CARD LANE STATUS: OK"), lines[-1])
        self.assertEqual(r.returncode, 0)
        import card_lane_status as st
        from unittest import mock
        pairs = [("CardArt", Path("a"), Path("b"), True), ("Roster", Path("a"), Path("b"), False)]
        with mock.patch.object(st, "lane_pairs", return_value=pairs):
            ok = st.report(pairs=pairs, quiet=True)
        self.assertFalse(ok)
        # summary function returns False when a pair differs
        with mock.patch.object(st, "lane_pairs", return_value=pairs):
            self.assertEqual(st.main(["--quiet"]), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
