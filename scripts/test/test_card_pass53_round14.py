"""Pass 53 round 14: wrong-type saved met values are dropped, only boolean true counts."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass53_pin import SERVER, MAP_SERVER, read, mirror, saved_src, STRICT_SAVED, STRICT_PARTY, clean_met, roster_rows


class T(unittest.TestCase):
    def test_wrong_type_met_values_dropped(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        self.assertIn(STRICT_SAVED, saved_src(src))
        self.assertIn(STRICT_PARTY, src)
        rows = roster_rows()
        raw = {"mica": True, "sable": "true", "orla": 1, "ines": {}, "wrenna": False, "cass": []}
        met = clean_met(raw, rows)
        self.assertTrue(met["mica"])
        for bad in ("sable", "orla", "ines", "wrenna", "cass"):
            self.assertFalse(met[bad], bad)
        self.assertEqual(sum(1 for v in met.values() if v), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
