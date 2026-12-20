"""Persist pushes then saves the full card state"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import *

class T(unittest.TestCase):
    def test_persist(self) -> None:
        doc_text(self)
        e2e_text(self)
        srv = read(SERVER)
        persist = between(srv, "local function persist(player)", "local revealEvent = nil")
        for token in ("local _, Save = saved(player)", "Save.push(player)", "Save.save(player)", "if not saveOk then"):
            self.assertIn(token, persist, token)
        self.assertLess(persist.index("Save.push(player)"), persist.index("Save.save(player)"))
        rows = roster_rows()
        target = target_row(rows)
        cards = stub_profile(rows)
        cards["met"][target["id"]] = True
        cards["revealed"][target["id"]] = True
        cards["party"] = [target["id"], "mica"]
        profile = {"cards": None}
        copy_persist(cards, profile)
        self.assertEqual(profile["cards"]["met"][target["id"]], True)
        self.assertEqual(profile["cards"]["revealed"][target["id"]], True)
        self.assertEqual(profile["cards"]["party"], [target["id"], "mica"])
        r = e2e_run()
        self.assertIn("STEP 8 OK persist", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
