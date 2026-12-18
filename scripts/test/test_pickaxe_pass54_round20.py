"""Pass 54 round 20: PickaxeClient guards malformed TARGET_STUDS (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass54_pin import check_round


class PickaxePass54Round20Test(unittest.TestCase):
    def test_round_20(self) -> None:
        check_round(self, 20)


if __name__ == "__main__":
    unittest.main()
