"""Pass 54 round 16: PickaxeJuiceClient.floatNumber guards malformed number hosts and billboards (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass54_pin import check_round


class PickaxePass54Round16Test(unittest.TestCase):
    def test_round_16(self) -> None:
        check_round(self, 16)


if __name__ == "__main__":
    unittest.main()
