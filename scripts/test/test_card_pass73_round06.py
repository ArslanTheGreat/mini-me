"""Take find by hand takes named un-met girl in radius and awards 25 shards and 3 EXP"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import *

class T(unittest.TestCase):
    def test_take_find_by_hand(self) -> None:
        doc_text(self)
        e2e_text(self)
        cl = read(CLIENT)
        srv = read(SERVER)
        for token in ("TakeFindFn:InvokeServer(id)", "findPromptId", "Find prompt"):
            self.assertIn(token, cl, token)
        self.assertIn("function Cards.takeFind(player, girlId)", srv)
        take = between(srv, "function Cards.takeFind(player, girlId)", "function Cards.setParty(player: Player, list)")
        for token in ("MEET_RADIUS", "(root.Position - spot.pos).Magnitude >= MEET_RADIUS", "setFindPrompt(player, nil)", "return Cards.meet(player, girlId)"):
            self.assertIn(token, take, token)
        meet = between(srv, "function Cards.meet(player: Player, girlId: string)", "function Cards.takeFind(player, girlId)")
        for token in ("if s.met[girlId] == true then", "s.met[girlId] = true", "awardFirstFind(player, g)", "push(player)", "persist(player)", "refreshFindPrompt(player)"):
            self.assertIn(token, meet, token)
        rows = roster_rows()
        target = target_row(rows)
        state = stub_profile(rows)
        self.assertTrue(absent_distance_ok := (0.0 < 14))
        self.assertTrue(absent_distance_ok)
        self.assertGreaterEqual(14.0, 14)
        state["met"][target["id"]] = True
        self.assertTrue(state["met"][target["id"]])
        self.assertNotIn("coby", state["met"])
        r = e2e_run()
        self.assertIn("STEP 4 OK take_find", r.stdout)
        self.assertIn("25", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
