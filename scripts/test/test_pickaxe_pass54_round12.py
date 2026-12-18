"""Pass 54 round 12: PickaxeSwing.playR6 guards malformed strike fields (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass54_pin import check_round


class PickaxePass54Round12Test(unittest.TestCase):
    def test_round_12(self) -> None:
        check_round(self, 12)


if __name__ == "__main__":
    unittest.main()
