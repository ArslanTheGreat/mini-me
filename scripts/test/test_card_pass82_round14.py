"""Card Audit Pass 82 round 14: card lane check 14 (TEST ONLY)."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass82_pin import run_round


class T(unittest.TestCase):
    def test_round14(self) -> None:
        run_round(14, self)


if __name__ == "__main__":
    unittest.main(verbosity=2)
