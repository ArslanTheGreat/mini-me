"""Target 3 fit at 320 px: the documented BuilderSans estimate measures every visible string and no single-line row clips."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT, ROSTER, ART, MAP_ART, CLIENT, SERVER, COMP, TRUTH, MAP_TRUTH,
    GROUND_SERVER, AUDIT, REPORT, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, ASSETS, MAP_ASSETS,
    read, load_audit, audit_result, json_run, roster_look_rows, expected_look)


class T(unittest.TestCase):
    def test_round11(self) -> None:
        module = load_audit(self)
        data = module.audit()
        fit = data["fit"]
        self.assertIn("BuilderSans", fit["width_estimate"])
        self.assertIn("card_pass45_pin.text_width", fit["width_estimate"])
        self.assertGreater(len(fit["rows"]), 200)
        self.assertEqual(fit["clipped"], [])
        self.assertEqual(data["faults"]["layout_fit"], [])
        for row in fit["rows"]:
            for key in ("string", "category", "context", "size", "box_w", "width", "fits_line", "lines", "clips"):
                self.assertIn(key, row)
            if not row.get("wrapped"):
                self.assertTrue(row["fits_line"], row)
            self.assertFalse(row["clips"], row)


if __name__ == "__main__":
    unittest.main(verbosity=2)
