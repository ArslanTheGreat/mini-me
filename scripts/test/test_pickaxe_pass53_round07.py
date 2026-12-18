"""Pass 53 round 07: PickaxeLadder.prices guards malformed price rows."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass53_pin import check_round


class PickaxePass53Round07Test(unittest.TestCase):
    def test_round_07(self) -> None:
        check_round(self, 7)


if __name__ == "__main__":
    unittest.main()
