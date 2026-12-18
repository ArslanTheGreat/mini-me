"""Pass 53 round 11: PickaxeSwing.release guards a malformed cancel token."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass53_pin import check_round


class PickaxePass53Round11Test(unittest.TestCase):
    def test_round_11(self) -> None:
        check_round(self, 11)


if __name__ == "__main__":
    unittest.main()
