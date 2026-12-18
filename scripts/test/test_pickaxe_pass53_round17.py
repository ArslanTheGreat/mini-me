"""Pass 53 round 17: Tools.describe guards malformed cooldown and reach."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass53_pin import check_round


class PickaxePass53Round17Test(unittest.TestCase):
    def test_round_17(self) -> None:
        check_round(self, 17)


if __name__ == "__main__":
    unittest.main()
