"""Target 2 close pair example: nearest one is named first, the other waits until done."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import *

class T(unittest.TestCase):
    def test_close_pair_nearest_first(self) -> None:
        doc = report_text(self)
        pairs = close_pairs()
        self.assertEqual(len(pairs), 59)
        first = next(p for p in pairs if {p["a"], p["b"]} == {"anwe", "coby"})
        self.assertEqual(first["d"], 5.0)
        self.assertIn("nearest", doc.lower())
        self.assertIn("move to the other only when the first is done", doc.lower())
        server = read(SERVER)
        watch = watch_src(server)
        self.assertIn("if dist < bestDist then", watch)
        self.assertIn("setFindPrompt(player, best)", watch)
        self.assertIn("setFindPrompt(player, nil)", take_src(server))
        client = read(CLIENT)
        self.assertIn("findPromptId = nil", client)
        self.assertIn("findPromptBusy = true", client)

if __name__ == "__main__":
    unittest.main(verbosity=2)
