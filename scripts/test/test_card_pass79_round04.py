"""Target 2 spelling: no unknown or misspelled words in player-visible strings, and the checker catches typos."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT, ROSTER, ART, MAP_ART, CLIENT, SERVER, COMP, TRUTH, MAP_TRUTH,
    GROUND_SERVER, AUDIT, REPORT, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, ASSETS, MAP_ASSETS,
    read, load_audit, audit_result, json_run, roster_look_rows, expected_look)


class T(unittest.TestCase):
    def test_round04(self) -> None:
        module = load_audit(self)
        data = module.audit()
        self.assertEqual(data["faults"]["spelling"], [])
        bad = module.spelling_faults(["recieve the card", "teh card"])
        self.assertTrue(any("recieve" in str(x) for x in bad), bad)
        self.assertTrue(any("teh" in str(x) for x in bad), bad)
        self.assertEqual(module.spelling_faults(["Nightglass bends the lamp light."]), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
