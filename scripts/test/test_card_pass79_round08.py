"""Target 2 plain label fix: every zone name starts with a capital letter, including Mine mouth and Bottom of the mine."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT, ROSTER, ART, MAP_ART, CLIENT, SERVER, COMP, TRUTH, MAP_TRUTH,
    GROUND_SERVER, AUDIT, REPORT, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, ASSETS, MAP_ASSETS,
    read, load_audit, audit_result, json_run, roster_look_rows, expected_look)


class T(unittest.TestCase):
    def test_round08(self) -> None:
        data = audit_result(self)
        self.assertEqual(data["faults"]["mixed_style"], [])
        zones = data["inventory"]["zones"]
        self.assertEqual(zones["cave"], "Mine mouth")
        self.assertEqual(zones["deep"], "Bottom of the mine")
        for name in zones.values():
            self.assertEqual(name[0], name[0].upper(), name)
        src = read(ROSTER)
        self.assertEqual(src, read(ROOT / "projects" / "hidden-gems" / "Shared" / "Roster.luau"))
        self.assertIn('name = "Mine mouth"', src)
        self.assertIn('name = "Bottom of the mine"', src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
