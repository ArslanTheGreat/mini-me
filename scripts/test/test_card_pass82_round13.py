"""Card Audit Pass 82 round 13: card lane check 13 (TEST ONLY)."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass82_pin import run_round


class T(unittest.TestCase):
    def test_round13(self) -> None:
        run_round(13, self)


if __name__ == "__main__":
    unittest.main(verbosity=2)
