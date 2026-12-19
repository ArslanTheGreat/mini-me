"""Pass 55 round 20: PickaxeJuiceClient.bindJuiceRemotes guards non-Instance remote children (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass55_pin import check_round


class PickaxePass55Round20Test(unittest.TestCase):
    def test_round_20(self) -> None:
        check_round(self, 20)


if __name__ == "__main__":
    unittest.main()
