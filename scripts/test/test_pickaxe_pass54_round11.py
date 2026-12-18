"""Pass 54 round 11: PickaxeSwing.faceAim guards a non-Instance HG_Turn child (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass54_pin import check_round


class PickaxePass54Round11Test(unittest.TestCase):
    def test_round_11(self) -> None:
        check_round(self, 11)


if __name__ == "__main__":
    unittest.main()
