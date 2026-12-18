"""Map audit pass 28 round 5: Guide.chips loops a raw Roster.all and indexes raw row fields (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass28Round5(unittest.TestCase):
    def test_chips_table_guards(self) -> None:
        for raw in pair("Guide"):
            block = raw[raw.index("local function chips()"):raw.index("function Guide.state(player)")]
            self.assertIn('local roster = if type(Roster.all) == "table" then Roster.all else {}', block)
            self.assertIn("for _, row in ipairs(roster) do", block)
            self.assertIn('local colour = if type(row) == "table" then (row.familyColour or row.clothColour or row.skinColour) else nil', block)
            self.assertNotIn("for _, row in ipairs(Roster.all or {}) do", block)


if __name__ == "__main__":
    unittest.main()
