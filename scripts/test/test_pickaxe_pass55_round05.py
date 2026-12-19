"""Pass 55 round 05: PickaxeSwing.fireImpact guards malformed source and startedWall (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass55_pin import check_round


class PickaxePass55Round05Test(unittest.TestCase):
    def test_round_05(self) -> None:
        check_round(self, 5)


if __name__ == "__main__":
    unittest.main()
