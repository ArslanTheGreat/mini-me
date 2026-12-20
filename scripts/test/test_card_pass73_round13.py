"""Rejoin from saved profile restores met, reveal and party"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import *

class T(unittest.TestCase):
    def test_rejoin_with_save(self) -> None:
        doc_text(self)
        e2e_text(self)
        srv = read(SERVER)
        saved = between(srv, "local function saved(player)", "local function of(player)")
        for token in ("if type(profile.cards) ~= \"table\" then", "local c = profile.cards", "c.met, c.bond, c.mode, c.revealed = met, bond, mode, revealed", "c.party = cleanPartyList(keptParty, c.met)"):
            self.assertIn(token, saved, token)
        rows = roster_rows()
        target = target_row(rows)
        profile = {"cards": None}
        cards = stub_profile(rows)
        cards["met"][target["id"]] = True
        cards["revealed"][target["id"]] = True
        cards["bond"][target["id"]] = cards["bond"].get(target["id"], 0)
        cards["party"] = [target["id"], "mica"]
        copy_persist(cards, profile)
        rejoin = saved_model(profile, rows)
        self.assertEqual(rejoin["met"][target["id"]], True)
        self.assertEqual(rejoin["revealed"][target["id"]], True)
        self.assertEqual(rejoin["party"], [target["id"], "mica"])
        r = e2e_run()
        self.assertIn("STEP 9 OK rejoin", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
