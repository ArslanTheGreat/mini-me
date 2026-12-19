"""Pass 53 round 18: PickaxeJuiceClient.ensurePool skips malformed old pool slots."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass53_pin import check_round


class PickaxePass53Round18Test(unittest.TestCase):
    def test_round_18(self) -> None:
        check_round(self, 18)


if __name__ == "__main__":
    unittest.main()
