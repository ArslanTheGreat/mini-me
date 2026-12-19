"""Pass 59 round 05: the first-find award is guarded and cannot block the unlock."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass59_pin import *

class T(unittest.TestCase):
    def test_award_is_guarded(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        award = award_src(src)
        self.assertIn('return require(script.Parent:WaitForChild("Wallet", 5))', award)
        self.assertIn('print("[Cards] first find award skipped: no Wallet")', award)
        self.assertEqual(award.count("pcall(function()"), 3)
        self.assertIn("return okShards and okExp", award)
        self.assertIn("awardFirstFind(player, g)", meet_src(src))

if __name__ == "__main__":
    unittest.main(verbosity=2)
