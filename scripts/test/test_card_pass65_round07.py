"""Target 2 client prompt shows one nearest name and one tap sends TakeFind."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import *

class T(unittest.TestCase):
    def test_client_prompt_one_tap(self) -> None:
        doc = report_text(self)
        client = read(CLIENT)
        self.assertIn('findPrompt.Name = "Find prompt"', client)
        self.assertIn("local findPromptLabel = Instance.new", client)
        self.assertIn("local findPromptId = nil", client)
        self.assertIn("local findPromptBusy = false", client)
        self.assertIn('local id = player:GetAttribute("HG_FindPrompt")', client)
        self.assertIn('findPromptLabel.Text = "Take " .. tostring(row.name) .. " - " .. tostring(row.rank) .. " " .. tostring(row.rarity)', client)
        self.assertIn("findPrompt.Visible = true", client)
        self.assertIn("findPromptId = nil", client)
        self.assertIn("findPrompt.Visible = false", client)
        self.assertIn("findPromptBusy = true", client)
        self.assertIn("TakeFindFn:InvokeServer(id)", client)
        self.assertIn("if findPromptBusy then", client)
        self.assertIn("one prompt", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
