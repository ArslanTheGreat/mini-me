"""Card Audit Pass 83 round 19: roster data check 19 (TEST ONLY)."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass83_pin import run_round


class T(unittest.TestCase):
    def test_round19(self) -> None:
        run_round(19, self)


if __name__ == "__main__":
    unittest.main(verbosity=2)
