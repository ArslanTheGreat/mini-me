"""Target 2 error-ish lines: every player-facing status line ends with a full stop, including Cards already started."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT, ROSTER, ART, MAP_ART, CLIENT, SERVER, MAP_SERVER, COMP, TRUTH, MAP_TRUTH,
    GROUND_SERVER, AUDIT, REPORT, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, ASSETS, MAP_ASSETS,
    read, load_audit, audit_result, json_run, roster_look_rows, expected_look)


class T(unittest.TestCase):
    def test_round10(self) -> None:
        data = audit_result(self)
        self.assertEqual(data["faults"]["mixed_style"], [])
        lines = data["inventory"]["error_lines"]
        for line in lines:
            self.assertTrue(line.endswith("."), line)
        for line in ("Cards already started.", "No player.", "A party needs at least one girl.",
                     "Only a card.", "No such girl.", "You have not met her yet.",
                     "Cards state failed.", "Cards party failed.", "Cards mode failed."):
            self.assertIn(line, lines)
        server = read(SERVER)
        self.assertIn('return "Cards already started."', server)
        self.assertEqual(server, read(MAP_SERVER))


if __name__ == "__main__":
    unittest.main(verbosity=2)
