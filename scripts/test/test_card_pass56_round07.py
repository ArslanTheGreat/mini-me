"""Pass 56 round 07: client header names current companion split."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass56_pin import *


class T(unittest.TestCase):
    def test_client_header_names_current_companion_split(self) -> None:
        src = read(CLIENT)
        head = src[:600]
        self.assertIn("GirlCompanions", head)
        self.assertNotIn("One card floats at the right shoulder", head)


if __name__ == "__main__":
    unittest.main(verbosity=2)
