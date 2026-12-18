"""Pass 56 round 03: PickaxeJuiceClient.clearLook guards malformed dust and break dust lists and slots (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass56_pin import check_round


class PickaxePass56Round03Test(unittest.TestCase):
    def test_round_03(self) -> None:
        check_round(self, 3)


if __name__ == "__main__":
    unittest.main()
