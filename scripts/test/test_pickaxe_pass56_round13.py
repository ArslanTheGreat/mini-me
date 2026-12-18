"""Pass 56 round 13: PickaxeCarry.resolve guards a non-Instance HGGrip joint child (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass56_pin import check_round


class PickaxePass56Round13Test(unittest.TestCase):
    def test_round_13(self) -> None:
        check_round(self, 13)


if __name__ == "__main__":
    unittest.main()
