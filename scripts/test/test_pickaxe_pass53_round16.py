"""Pass 53 round 16: Tools.describe guards malformed tier parts."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass53_pin import check_round


class PickaxePass53Round16Test(unittest.TestCase):
    def test_round_16(self) -> None:
        check_round(self, 16)


if __name__ == "__main__":
    unittest.main()
