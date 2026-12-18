"""Map audit pass 26 round 4: SeamRush.start indexes raw cavern.TIERS (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass26Round4(unittest.TestCase):
    def test_start_cavern_table_guard(self) -> None:
        for raw in pair("SeamRush"):
            block = raw[raw.index("function SeamRush.start(cavern)"):raw.index("Players.PlayerRemoving:Connect")]
            self.assertIn('if type(cavern) == "table" and type(cavern.TIERS) == "table" then', block)
            self.assertNotIn("if cavern and cavern.TIERS then", block)

if __name__ == "__main__":
    unittest.main()
