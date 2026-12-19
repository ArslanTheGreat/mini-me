"""Target 1 client refreshes the next prompt on the same tap response."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass66_pin import *

class T(unittest.TestCase):
    def test_next_prompt_immediate_client(self) -> None:
        doc = report_text(self)
        client = read(CLIENT)
        block = between(client, "findPrompt.Activated:Connect(function()", "player:GetAttributeChangedSignal(\"HG_FindPrompt\")")
        self.assertIn("findPrompt.Visible = false", block)
        self.assertIn("TakeFindFn:InvokeServer(id)", block)
        self.assertIn("state = fresh", block)
        self.assertIn("refreshAllNow()", block)
        self.assertIn("refreshFindPrompt()", block)
        self.assertLess(block.index("TakeFindFn:InvokeServer(id)"), block.index("refreshAllNow()"))
        self.assertLess(block.index("refreshAllNow()"), block.rindex("refreshFindPrompt()"))
        self.assertIn("same tap", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
