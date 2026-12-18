"""Pass 53 round 20: PickaxeJuiceClient.coreNear skips a non-finite core position."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass53_pin import check_round


class PickaxePass53Round20Test(unittest.TestCase):
    def test_round_20(self) -> None:
        check_round(self, 20)


if __name__ == "__main__":
    unittest.main()
