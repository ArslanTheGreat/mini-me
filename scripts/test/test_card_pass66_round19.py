"""Pass 66 source tokens stay in the allowed files only and preserve pass 65 manual take."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass66_pin import *

class T(unittest.TestCase):
    def test_source_chain_tokens(self) -> None:
        report_text(self)
        server = read(SERVER)
        client = read(CLIENT)
        self.assertIn("local function refreshFindPrompt(player)", server)
        self.assertIn("PROMPT_SWITCH_MARGIN", server)
        self.assertIn("refreshFindPrompt(player)", meet_src(server))
        self.assertIn("Cards.takeFind(player, tostring(girlId))", server)
        self.assertIn("TakeFindFn:InvokeServer(id)", client)
        self.assertIn('player:GetAttribute("HG_FindPrompt")', client)
        self.assertNotIn("Cards.meet", watch66_src(server))

if __name__ == "__main__":
    unittest.main(verbosity=2)
