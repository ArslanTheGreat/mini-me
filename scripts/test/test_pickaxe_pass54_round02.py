"""Pass 54 round 02: PickaxeJuice module load guards a non-string ladder key (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass54_pin import check_round


class PickaxePass54Round02Test(unittest.TestCase):
    def test_round_02(self) -> None:
        check_round(self, 2)


if __name__ == "__main__":
    unittest.main()
