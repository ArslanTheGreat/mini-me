"""Target 2 prompt hides for nil, met or missing rows and refreshes on attribute change."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import *

class T(unittest.TestCase):
    def test_prompt_hide_and_refresh(self) -> None:
        report_text(self)
        client = read(CLIENT)
        block = between(client, "local function refreshFindPrompt()", "-- ---------------------------------------------------------------- the party edge")
        self.assertIn('if type(row) ~= "table" or type(id) ~= "string" or (live and live.met == true) then', block)
        self.assertIn("findPromptId = nil", block)
        self.assertIn("findPrompt.Visible = false", block)
        self.assertIn("(live and live.met == true)", block)
        self.assertIn('player:GetAttributeChangedSignal("HG_FindPrompt"):Connect(refreshFindPrompt)', block)
        self.assertIn("TakeFindFn:InvokeServer(id)", block)
        self.assertNotIn("TakeFindFn:InvokeServer", client[:client.index("local function refreshFindPrompt()")])

if __name__ == "__main__":
    unittest.main(verbosity=2)
