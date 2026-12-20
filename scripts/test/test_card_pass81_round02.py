"""Card Audit Pass 81 round 02: drawn fallback check 2 (TEST ONLY)."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass81_pin import run_round


class T(unittest.TestCase):
    def test_round02(self) -> None:
        run_round(2, self)


if __name__ == "__main__":
    unittest.main(verbosity=2)
