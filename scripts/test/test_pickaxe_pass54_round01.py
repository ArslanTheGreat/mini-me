"""Pass 54 round 01: PickaxeLadder.meshFor guards a non-string borrow key (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass54_pin import check_round


class PickaxePass54Round01Test(unittest.TestCase):
    def test_round_01(self) -> None:
        check_round(self, 1)


if __name__ == "__main__":
    unittest.main()
