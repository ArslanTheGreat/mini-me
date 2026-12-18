"""Pass 55 round 19: PickaxeJuiceClient.floatNumber requires an Instance billboard (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass55_pin import check_round


class PickaxePass55Round19Test(unittest.TestCase):
    def test_round_19(self) -> None:
        check_round(self, 19)


if __name__ == "__main__":
    unittest.main()
