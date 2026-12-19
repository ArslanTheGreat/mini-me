"""Pass 53 round 03: starter mica unlocks by design for a new profile and all other girls start locked."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import SERVER, MAP_SERVER, read, mirror, between, roster_rows
from card_pass53_pin import clean_met, STRICT_SAVED


class T(unittest.TestCase):
    def test_starter_mica_unlocks_on_blank(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        blank = between(src, "local function blank()", "local function saved(player)")
        self.assertIn('local met, bond, mode, revealed = { [STARTER] = true }, {}, {}, {}', blank)
        self.assertIn("party = { STARTER }", blank)
        self.assertIn('local STARTER = "mica"', src)
        self.assertIn(STRICT_SAVED, between(src, "local function saved(player)", "local function of(player)"))
        rows = roster_rows()
        met = clean_met({"mica": True}, rows)
        self.assertTrue(met["mica"])
        self.assertEqual(sum(1 for v in met.values() if v), 1)
        self.assertEqual(len(met), 43)


if __name__ == "__main__":
    unittest.main(verbosity=2)
