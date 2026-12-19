"""Pass 55 round 16: PickaxeJuiceClient.ensurePool guards a non-table hit pool (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass55_pin import check_round


class PickaxePass55Round16Test(unittest.TestCase):
    def test_round_16(self) -> None:
        check_round(self, 16)


if __name__ == "__main__":
    unittest.main()
