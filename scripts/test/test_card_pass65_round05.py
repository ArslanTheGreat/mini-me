"""Target 2 one prompt state only: the server clears the old prompt before the next girl."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import *

class T(unittest.TestCase):
    def test_prompt_single_state(self) -> None:
        doc = report_text(self)
        server = read(SERVER)
        block = between(server, "local findPrompts = {}", "local function watchFinds()")
        self.assertIn("local function setFindPrompt(player, spot)", block)
        self.assertIn("if findPrompts[player] == id then", block)
        self.assertIn("findPrompts[player] = id", block)
        self.assertIn('player:SetAttribute("HG_FindPrompt", id)', block)
        self.assertIn("setFindPrompt(player, nil)", take_src(server))
        self.assertNotIn("findPrompts[player] = {", block)
        self.assertIn("one find prompt", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
