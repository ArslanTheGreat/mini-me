"""Pass 55 round 14: PickaxeCarry.attach guards a non-Instance Handle child (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass55_pin import check_round


class PickaxePass55Round14Test(unittest.TestCase):
    def test_round_14(self) -> None:
        check_round(self, 14)


if __name__ == "__main__":
    unittest.main()
