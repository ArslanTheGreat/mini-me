"""Pass 53 round 15: Tools.build guards a malformed grip CFrame."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass53_pin import check_round


class PickaxePass53Round15Test(unittest.TestCase):
    def test_round_15(self) -> None:
        check_round(self, 15)


if __name__ == "__main__":
    unittest.main()
