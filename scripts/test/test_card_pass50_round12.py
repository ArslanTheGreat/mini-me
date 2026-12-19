"""Pass 50 round 12: duplicate and over-cap companion party entries are dropped."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass50_pin import ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between, offsets, card_height


class T(unittest.TestCase):
    def test_companion_party_sanitize(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        pkey = between(src, "local function partyKey()", "local function tableOf(value)")
        for token in ("local seen = {}", "not seen[id]", "#parts < MAX_CARDS", "seen[id] = true"):
            self.assertIn(token, pkey, token)
        san = between(src, "local function sanitizeState()", "local function girlById(id)")
        self.assertIn("if type(id) == \"string\" and id ~= \"\" then", san)
        self.assertIn("state.party = party", san)


if __name__ == "__main__":
    unittest.main(verbosity=2)
