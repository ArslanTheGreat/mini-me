"""Pass 54 round 15: PickaxeJuiceClient.clearLook guards a malformed chip list or slot (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass54_pin import check_round


class PickaxePass54Round15Test(unittest.TestCase):
    def test_round_15(self) -> None:
        check_round(self, 15)


if __name__ == "__main__":
    unittest.main()
