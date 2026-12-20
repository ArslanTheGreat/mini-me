"""Target 2 placeholder: no debug or format placeholder word reaches the screen; console tags stay off screen."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT, ROSTER, ART, MAP_ART, CLIENT, SERVER, COMP, TRUTH, MAP_TRUTH,
    GROUND_SERVER, AUDIT, REPORT, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, ASSETS, MAP_ASSETS,
    read, load_audit, audit_result, json_run, roster_look_rows, expected_look)


class T(unittest.TestCase):
    def test_round05(self) -> None:
        module = load_audit(self)
        data = module.audit()
        self.assertEqual(data["faults"]["placeholder"], [])
        bad = module.placeholder_faults(["TODO card", "nil", "value %s"])
        self.assertGreaterEqual(len(bad), 3, bad)
        self.assertEqual(data["inventory"]["console_tags"], ["CardArt", "Cards", "Find", "Ground"])
        screen = " ".join(data["strings"]["screen"])
        for tag in ("[CardArt]", "[Cards]", "[Find]", "[Ground]", "TODO", "FIXME"):
            self.assertNotIn(tag, screen)


if __name__ == "__main__":
    unittest.main(verbosity=2)
