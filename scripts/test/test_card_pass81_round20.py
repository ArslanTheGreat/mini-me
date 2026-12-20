"""Card Audit Pass 81 round 20: drawn fallback check 20 (TEST ONLY)."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass81_pin import run_round


class T(unittest.TestCase):
    def test_round20(self) -> None:
        run_round(20, self)


if __name__ == "__main__":
    unittest.main(verbosity=2)
