"""Pass 53 round 19: PickaxeJuiceClient.floatNumber guards a malformed number slot."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass53_pin import check_round


class PickaxePass53Round19Test(unittest.TestCase):
    def test_round_19(self) -> None:
        check_round(self, 19)


if __name__ == "__main__":
    unittest.main()
