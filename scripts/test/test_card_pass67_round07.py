"""Target 2 response says taken true and only the named girl is met."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import *

class T(unittest.TestCase):
    def test_taken_response_named_only(self) -> None:
        report_text(self)
        server = read(SERVER)
        self.assertIn("fresh.taken = ok and result == true", server)
        client = read(CLIENT)
        block = between(client, "findPrompt.Activated:Connect(function()", 'player:GetAttributeChangedSignal("HG_FindPrompt")')
        self.assertIn("TakeFindFn:InvokeServer(id)", block)
        self.assertIn("if ok and type(fresh) == \"table\" then", block)
        self.assertIn("state = fresh", block)
        self.assertIn("refreshFindPrompt()", block)
        self.assertIn("confirm the named girl is the one met", report_text(self).lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
