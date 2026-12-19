"""Card audit pass 41 round 11: collection card tap guards PartyFn errors and still opens detail."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass41_pin import CARDS, read


class T(unittest.TestCase):
    def test_grid_tap_party_call_guarded(self) -> None:
        src = read(CARDS)
        start = src.index("local list = { girl.id }")
        block = src[start:src.index("openDetail(girl)", start)]
        self.assertIn("local previousState = state", block)
        self.assertIn("local partyOk = pcall(function()", block)
        self.assertIn("state = PartyFn:InvokeServer(list) or state", block)
        self.assertIn("if not partyOk then", block)
        self.assertIn("if type(state) ~= \"table\" then", block)
        self.assertIn("openDetail(girl)", src[start:src.index("openDetail(girl)", start) + 20])


if __name__ == "__main__":
    unittest.main(verbosity=2)
