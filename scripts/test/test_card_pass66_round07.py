"""Target 2 prompt attribute only changes when the chosen girl changes, so the UI stays stable."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass66_pin import *

class T(unittest.TestCase):
    def test_prompt_stable_attribute_client(self) -> None:
        report_text(self)
        server = read(SERVER)
        client = read(CLIENT)
        block = between(server, "local findPrompts = {}", "local function watchFinds()")
        self.assertIn("if findPrompts[player] == id then", block)
        self.assertIn("return", block)
        self.assertIn("findPrompts[player] = id", block)
        self.assertIn('player:SetAttribute("HG_FindPrompt", id)', block)
        ref = between(client, "local function refreshFindPrompt()", "-- ---------------------------------------------------------------- the party edge")
        self.assertIn("findPromptId = id", ref)
        self.assertIn("findPrompt.Visible = true", ref)
        self.assertIn("findPromptLabel.Text = \"Take \"", ref)

if __name__ == "__main__":
    unittest.main(verbosity=2)
