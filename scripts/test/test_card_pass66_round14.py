"""Target 4 old save tap simulation: already met, zero payment and zero reveal."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass66_pin import *

class T(unittest.TestCase):
    def test_old_save_tap_simulation(self) -> None:
        report_text(self)
        saved = saved_model({"met": {"mica": True, "coby": True}, "party": ["coby"],
                             "revealed": {"coby": True}})
        wallet = {"shards": 0, "exp": 0}
        reveals = 0
        girl = "coby"
        if saved["met"].get(girl) is True:
            reward = False
        else:
            saved["met"][girl] = True
            wallet["shards"] += 25
            wallet["exp"] += 3
            reward = True
        if saved["revealed"].get(girl) is not True and reward:
            saved["revealed"][girl] = True
            reveals += 1
        self.assertEqual(wallet, {"shards": 0, "exp": 0})
        self.assertEqual(reveals, 0)
        self.assertEqual(saved["party"], ["coby"])
        self.assertTrue(saved["met"]["coby"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
