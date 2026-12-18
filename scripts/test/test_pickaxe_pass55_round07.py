"""Pass 55 round 07: PickaxeClient.retryCarry guards non-Instance tool and character (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass55_pin import check_round


class PickaxePass55Round07Test(unittest.TestCase):
    def test_round_07(self) -> None:
        check_round(self, 7)


if __name__ == "__main__":
    unittest.main()
