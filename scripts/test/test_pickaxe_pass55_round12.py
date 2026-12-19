"""Pass 55 round 12: ToolInput.showSpyglass guards a non-Camera CurrentCamera (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass55_pin import check_round


class PickaxePass55Round12Test(unittest.TestCase):
    def test_round_12(self) -> None:
        check_round(self, 12)


if __name__ == "__main__":
    unittest.main()
