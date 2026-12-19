"""Map audit pass 26 round 1: SeamRush pay table reads raw Config.economy.rushPay (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass26Round1(unittest.TestCase):
    def test_rush_pay_config_guard(self) -> None:
        for raw in pair("SeamRush"):
            self.assertIn('local economy = if type(Config) == "table" and type(Config.economy) == "table" then Config.economy else {}', raw)
            self.assertIn("SeamRush.PAY = if type(economy.rushPay) == \"table\" then economy.rushPay else { timber = 30, dark = 45, vault = 75, village = 30 }", raw)
            self.assertNotIn("SeamRush.PAY = Config.economy.rushPay", raw)

if __name__ == "__main__":
    unittest.main()
