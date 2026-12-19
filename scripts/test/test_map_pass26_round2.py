"""Map audit pass 26 round 2: SeamRush.tierById loops a raw cavernTiers list (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass26Round2(unittest.TestCase):
    def test_tier_by_id_table_guard(self) -> None:
        for raw in pair("SeamRush"):
            block = raw[raw.index("local function tierById"):raw.index("local function nodesFolder")]
            self.assertIn('if type(cavernTiers) ~= "table" then', block)
            self.assertIn('if type(tier) == "table" and tier.id == id then', block)
            self.assertNotIn("for _, tier in ipairs(cavernTiers or {}) do", block)

if __name__ == "__main__":
    unittest.main()
