"""Pass 53 round 01: PickaxeClip.describe guards malformed clip constants."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass53_pin import check_round


class PickaxePass53Round01Test(unittest.TestCase):
    def test_round_01(self) -> None:
        check_round(self, 1)


if __name__ == "__main__":
    unittest.main()
