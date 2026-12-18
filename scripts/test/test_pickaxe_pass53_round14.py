"""Pass 53 round 14: Tools.build skips malformed tier part specs."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass53_pin import check_round


class PickaxePass53Round14Test(unittest.TestCase):
    def test_round_14(self) -> None:
        check_round(self, 14)


if __name__ == "__main__":
    unittest.main()
