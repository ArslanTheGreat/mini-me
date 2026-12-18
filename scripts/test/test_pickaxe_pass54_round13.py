"""Pass 54 round 13: PickaxeSwing guards a missing PlayerRemoving signal (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass54_pin import check_round


class PickaxePass54Round13Test(unittest.TestCase):
    def test_round_13(self) -> None:
        check_round(self, 13)


if __name__ == "__main__":
    unittest.main()
