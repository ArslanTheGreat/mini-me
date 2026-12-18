"""Pass 55 round 01: PickaxeTiers module load guards non-string ladder keys and names (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass55_pin import check_round


class PickaxePass55Round01Test(unittest.TestCase):
    def test_round_01(self) -> None:
        check_round(self, 1)


if __name__ == "__main__":
    unittest.main()
