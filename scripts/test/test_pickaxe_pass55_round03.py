"""Pass 55 round 03: PickaxeSwing.holdTime guards malformed contact times on a hold (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass55_pin import check_round


class PickaxePass55Round03Test(unittest.TestCase):
    def test_round_03(self) -> None:
        check_round(self, 3)


if __name__ == "__main__":
    unittest.main()
