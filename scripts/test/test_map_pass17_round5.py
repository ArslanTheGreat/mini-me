"""Pass 17 round 5: the headless Shop specs do not provide the GemGrowth sibling."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FIRST = ROOT / "scripts" / "test" / "test_first_two_minutes_audit.py"
PASS3 = ROOT / "scripts" / "test" / "test_map_pass3_round16.py"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass17Round5(unittest.TestCase):
    def test_first_two_minutes_shim_has_gemgrowth(self) -> None:
        source = text(FIRST)
        self.assertIn("local Growth = HG.GROWTH", source)
        self.assertIn("HG.GROWTH = {", source)
        self.assertIn("screen = function(profile)", source)

    def test_map_pass3_shim_has_gemgrowth(self) -> None:
        source = text(PASS3)
        self.assertIn("local growthMock = {", source)
        self.assertIn('if name == "GemGrowth" then return growthMock end', source)

    def test_shop_tests_pass(self) -> None:
        from scripts.test import test_first_two_minutes_audit as first
        from scripts.test import test_map_pass3_round16 as pass3

        suite = unittest.TestSuite([
            first.ShopBuyAuditTest("test_stone_row_and_single_spend"),
            pass3.MapPass3Round16("test_buy_works_only_with_both_currencies"),
        ])
        result = unittest.TestResult()
        suite.run(result)
        self.assertTrue(result.wasSuccessful(), "\n".join(str(e) for e in result.failures + result.errors))


if __name__ == "__main__":
    unittest.main()
