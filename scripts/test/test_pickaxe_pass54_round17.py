"""Pass 54 round 17: PickaxeJuiceClient.seamNear guards a non-table seam finder result (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass54_pin import check_round


class PickaxePass54Round17Test(unittest.TestCase):
    def test_round_17(self) -> None:
        check_round(self, 17)


if __name__ == "__main__":
    unittest.main()
