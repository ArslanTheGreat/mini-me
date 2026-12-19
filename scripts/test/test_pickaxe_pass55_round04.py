"""Pass 55 round 04: PickaxeSwing.playR6 guards malformed pattern totals (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass55_pin import check_round


class PickaxePass55Round04Test(unittest.TestCase):
    def test_round_04(self) -> None:
        check_round(self, 4)


if __name__ == "__main__":
    unittest.main()
