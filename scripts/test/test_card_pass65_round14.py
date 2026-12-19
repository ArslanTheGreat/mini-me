"""Target 4 client does not take a find on load; only the prompt tap calls TakeFind."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import *

class T(unittest.TestCase):
    def test_client_no_auto_take(self) -> None:
        report_text(self)
        client = read(CLIENT)
        self.assertEqual(client.count("TakeFindFn:InvokeServer"), 1)
        self.assertLess(client.index("findPrompt.Activated:Connect"), client.index("TakeFindFn:InvokeServer(id)"))
        self.assertIn("refreshFindPrompt()", client[client.index("task.spawn(function()"):])
        self.assertNotIn("TakeFindFn:Invoke(", client[client.index("task.spawn(function()"):])

if __name__ == "__main__":
    unittest.main(verbosity=2)
