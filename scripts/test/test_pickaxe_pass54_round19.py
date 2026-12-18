"""Pass 54 round 19: PickaxeCarry.attach guards non-Instance arm or torso children (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass54_pin import check_round


class PickaxePass54Round19Test(unittest.TestCase):
    def test_round_19(self) -> None:
        check_round(self, 19)


if __name__ == "__main__":
    unittest.main()
