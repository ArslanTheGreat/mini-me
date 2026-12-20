"""Target 2 nil or empty: the tap page ability pill, face ability, sentence and unknown name never show blank."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT, ROSTER, ART, MAP_ART, CLIENT, SERVER, COMP, TRUTH, MAP_TRUTH,
    GROUND_SERVER, AUDIT, REPORT, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, ASSETS, MAP_ASSETS,
    read, load_audit, audit_result, json_run, roster_look_rows, expected_look)


class T(unittest.TestCase):
    def test_round06(self) -> None:
        module = load_audit(self)
        data = module.audit()
        self.assertEqual(data["faults"]["nil_empty"], [])
        states = module.ability_states()
        self.assertEqual(states["page_pill_empty"], "Ability")
        self.assertEqual(states["page_pill_space"], "Ability")
        self.assertEqual(states["page_pill_nil"], "Ability")
        self.assertEqual(states["face_empty"], "Ability")
        self.assertEqual(states["face_space"], "Ability")
        self.assertEqual(states["sentence_empty"], "No ability recorded.")
        art = read(ART)
        self.assertIn('if not string.find(abilityName, "%S") or abilityName == "?" then', art)
        self.assertIn('if clean == "?" then', art)
        self.assertEqual(art, read(MAP_ART))


if __name__ == "__main__":
    unittest.main(verbosity=2)
