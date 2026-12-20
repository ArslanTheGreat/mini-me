"""Target 2 nil or empty: the FindTruth world label never prints an empty rarity or dangling tail."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT, ROSTER, ART, MAP_ART, CLIENT, SERVER, COMP, TRUTH, MAP_TRUTH,
    GROUND_SERVER, AUDIT, REPORT, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, ASSETS, MAP_ASSETS,
    read, load_audit, audit_result, json_run, roster_look_rows, expected_look)


class T(unittest.TestCase):
    def test_round07(self) -> None:
        module = load_audit(self)
        data = module.audit()
        self.assertEqual(data["faults"]["nil_empty"], [])
        self.assertEqual(module.truth_label("Rook Halloway", "A", None), "Rook Halloway  -  A ?")
        self.assertEqual(module.truth_label("Rook Halloway", None, None), "Rook Halloway  -  ? ?")
        truth = read(TRUTH)
        self.assertIn('tostring(f.rarity or "?")', truth)
        self.assertEqual(truth, read(MAP_TRUTH))


if __name__ == "__main__":
    unittest.main(verbosity=2)
