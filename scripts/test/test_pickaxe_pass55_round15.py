"""Pass 55 round 15: PickaxeJuiceClient.fxFolder guards a non-Instance folder child (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass55_pin import check_round


class PickaxePass55Round15Test(unittest.TestCase):
    def test_round_15(self) -> None:
        check_round(self, 15)


if __name__ == "__main__":
    unittest.main()
