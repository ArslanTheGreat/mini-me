"""Pass 53 round 10: Tools.reach guards a malformed reach value."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass53_pin import check_round


class PickaxePass53Round10Test(unittest.TestCase):
    def test_round_10(self) -> None:
        check_round(self, 10)


if __name__ == "__main__":
    unittest.main()
