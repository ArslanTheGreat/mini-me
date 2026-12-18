"""Pass 56 round 05: PickaxeJuiceClient.clearLook guards malformed crack slots and tween/part lists (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass56_pin import check_round


class PickaxePass56Round05Test(unittest.TestCase):
    def test_round_05(self) -> None:
        check_round(self, 5)


if __name__ == "__main__":
    unittest.main()
