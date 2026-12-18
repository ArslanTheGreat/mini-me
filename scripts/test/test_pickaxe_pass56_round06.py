"""Pass 56 round 06: PickaxeJuiceClient.clearLook guards a malformed weak-spot list and slot (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass56_pin import check_round


class PickaxePass56Round06Test(unittest.TestCase):
    def test_round_06(self) -> None:
        check_round(self, 6)


if __name__ == "__main__":
    unittest.main()
