"""Permanent pass 68 guard: award key, wallet, save and HUD read must use the same currency name."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import card_pass68_guard as guard

class T(unittest.TestCase):
    def test_currency_keys_agree(self) -> None:
        self.assertEqual(guard.errors(), [])

if __name__ == "__main__":
    unittest.main(verbosity=2)
