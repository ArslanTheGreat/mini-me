"""Pass 56 round 12: PickaxeCarry.resolve guards non-Instance arm and torso children (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass56_pin import check_round


class PickaxePass56Round12Test(unittest.TestCase):
    def test_round_12(self) -> None:
        check_round(self, 12)


if __name__ == "__main__":
    unittest.main()
