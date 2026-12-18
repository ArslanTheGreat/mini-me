"""Pass 55 round 02: PickaxeSwing.faceAim guards a non-Instance root child (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass55_pin import check_round


class PickaxePass55Round02Test(unittest.TestCase):
    def test_round_02(self) -> None:
        check_round(self, 2)


if __name__ == "__main__":
    unittest.main()
