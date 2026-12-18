"""Pass 56 round 15: PickaxeSwing.faceAim guards a non-Instance Humanoid child (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass56_pin import check_round


class PickaxePass56Round15Test(unittest.TestCase):
    def test_round_15(self) -> None:
        check_round(self, 15)


if __name__ == "__main__":
    unittest.main()
