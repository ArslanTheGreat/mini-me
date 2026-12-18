"""Pass 53 round 02: PickaxeClip.describePattern guards malformed strike fields."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass53_pin import check_round


class PickaxePass53Round02Test(unittest.TestCase):
    def test_round_02(self) -> None:
        check_round(self, 2)


if __name__ == "__main__":
    unittest.main()
