"""Target 2 plain label fix: heritage labels capitalise Black and White the same way as Black or White alone."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT, ROSTER, ART, MAP_ART, CLIENT, SERVER, COMP, TRUTH, MAP_TRUTH,
    GROUND_SERVER, AUDIT, REPORT, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, ASSETS, MAP_ASSETS,
    read, load_audit, audit_result, json_run, roster_look_rows, expected_look)


class T(unittest.TestCase):
    def test_round09(self) -> None:
        data = audit_result(self)
        self.assertEqual(data["faults"]["mixed_style"], [])
        heritage = data["inventory"]["heritage"]
        mixed = [v for v in heritage.values() if v.startswith("Mixed")]
        self.assertEqual(len(mixed), 5)
        for value in mixed:
            self.assertEqual(value, "Mixed, Black and White")
            self.assertEqual(value, value.replace("white", "White"))
        src = read(ROSTER)
        self.assertEqual(src.count('"Mixed, Black and White"'), 5)
        self.assertNotIn('"Mixed, Black and white"', src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
