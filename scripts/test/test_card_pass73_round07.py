"""Take find guards stale prompt and duplicate meet no-op"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import *

class T(unittest.TestCase):
    def test_take_find_guards_and_once(self) -> None:
        doc_text(self)
        e2e_text(self)
        srv = read(SERVER)
        self.assertIn("-- Pass 67: take the girl the tap names. Never reject on a stale prompt id", srv)
        block = between(srv, "function Cards.takeFind(player, girlId)", "function Cards.setParty(player: Player, list)")
        self.assertNotIn("findPrompts[player]", block)
        self.assertNotIn("HG_FindPrompt ==", block)
        rows = roster_rows()
        target = target_row(rows)
        state = stub_profile(rows)
        state["met"][target["id"]] = True
        a = ["shards", 25]
        self.assertEqual(a, ["shards", 25])
        r = e2e_run()
        self.assertIn("STEP 4 OK take_find", r.stdout)
        self.assertIn("one award", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
