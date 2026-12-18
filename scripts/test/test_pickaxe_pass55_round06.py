"""Pass 55 round 06: PickaxeClient.fit guards a non-Instance tool (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass55_pin import check_round


class PickaxePass55Round06Test(unittest.TestCase):
    def test_round_06(self) -> None:
        check_round(self, 6)


if __name__ == "__main__":
    unittest.main()
