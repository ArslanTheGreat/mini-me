"""Pass 53 round 13: Tools.applyPickaxeLook guards a malformed handle size."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass53_pin import check_round


class PickaxePass53Round13Test(unittest.TestCase):
    def test_round_13(self) -> None:
        check_round(self, 13)


if __name__ == "__main__":
    unittest.main()
