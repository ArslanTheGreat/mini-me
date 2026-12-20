"""Target 2 takeFind only meets the prompted nearest un-met girl within radius."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import *

class T(unittest.TestCase):
    def test_take_find_manual_validation(self) -> None:
        doc = report_text(self)
        server = read(SERVER)
        take = take_src(server)
        self.assertIn("function Cards.takeFind(player", server)
        self.assertNotIn('player:GetAttribute("HG_FindPrompt") ~= girlId', take)
        self.assertIn("Pass 67: take the girl the tap names", take)
        self.assertIn("(root.Position - spot.pos).Magnitude >= MEET_RADIUS", take)
        self.assertIn("setFindPrompt(player, nil)", take)
        self.assertIn("return Cards.meet(player, girlId)", take)
        self.assertIn('takeFindFn.Name = "TakeFind"', server)
        self.assertLess(server.index('takeFindFn.Name = "TakeFind"'), server.index("folder.Parent = ReplicatedStorage"))
        self.assertIn("takefind", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
