"""Pass 53 round 09: Tools.cooldown guards a malformed cooldown value."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass53_pin import check_round


class PickaxePass53Round09Test(unittest.TestCase):
    def test_round_09(self) -> None:
        check_round(self, 9)


if __name__ == "__main__":
    unittest.main()
