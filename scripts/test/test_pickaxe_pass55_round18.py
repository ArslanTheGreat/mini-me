"""Pass 55 round 18: PickaxeJuiceClient.clearLook guards malformed slash slots and tween lists (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass55_pin import check_round


class PickaxePass55Round18Test(unittest.TestCase):
    def test_round_18(self) -> None:
        check_round(self, 18)


if __name__ == "__main__":
    unittest.main()
