"""Map audit pass 29 round 20: GemkinMine.stats indexes raw Roster.byId with a non-string id (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass29Round20(unittest.TestCase):
    def test_stats_roster_id_guard(self) -> None:
        raw = (MAP / "Top" / "GemkinMine.luau").read_text(encoding="utf-8")
        block = raw[raw.index("function GemkinMine.stats(p, id)"):raw.index("local level, step = GemkinMine.levelOf")]
        self.assertIn('if type(Roster) ~= "table" or type(Roster.byId) ~= "table" or type(id) ~= "string" then', block)
        self.assertIn("return nil", block)
        self.assertLess(block.index('type(Roster.byId) ~= "table"'), block.index("Roster.byId[id]"), block)

if __name__ == "__main__":
    unittest.main()
