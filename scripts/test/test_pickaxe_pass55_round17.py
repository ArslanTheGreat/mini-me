"""Pass 55 round 17: PickaxeJuiceClient.clearLook guards a malformed number list and slot (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass55_pin import check_round


class PickaxePass55Round17Test(unittest.TestCase):
    def test_round_17(self) -> None:
        check_round(self, 17)


if __name__ == "__main__":
    unittest.main()
