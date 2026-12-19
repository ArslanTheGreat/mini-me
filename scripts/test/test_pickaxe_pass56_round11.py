"""Pass 56 round 11: PickaxeCarry.resolve guards a non-Instance Handle child (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass56_pin import check_round


class PickaxePass56Round11Test(unittest.TestCase):
    def test_round_11(self) -> None:
        check_round(self, 11)


if __name__ == "__main__":
    unittest.main()
