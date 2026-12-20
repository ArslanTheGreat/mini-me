"""Pass 67 source chain tokens preserve manual find prompt and named take."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import *

class T(unittest.TestCase):
    def test_source_chain(self) -> None:
        report_text(self)
        server = read(SERVER)
        client = read(CLIENT)
        take = take_src(server)
        self.assertIn("setFindPrompt(player, nil)", take)
        self.assertIn("return Cards.meet(player, girlId)", take)
        self.assertIn('player:SetAttribute("HG_FindPrompt", id)', server)
        self.assertIn("refreshFindPrompt(player)", meet_src(server))
        self.assertIn("TakeFindFn:InvokeServer(id)", client)
        self.assertIn("pcall(persist, player)", player_removing_src(server))

if __name__ == "__main__":
    unittest.main(verbosity=2)
