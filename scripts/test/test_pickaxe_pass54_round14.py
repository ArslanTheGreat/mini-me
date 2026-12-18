"""Pass 54 round 14: PickaxeJuiceClient.clearLook guards a non-table pool or flash (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass54_pin import check_round


class PickaxePass54Round14Test(unittest.TestCase):
    def test_round_14(self) -> None:
        check_round(self, 14)


if __name__ == "__main__":
    unittest.main()
