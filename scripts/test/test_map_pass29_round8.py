"""Map audit pass 29 round 8: Clutter.blocked trusts a non-Vector3 pos and raw Roster list (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass29Round8(unittest.TestCase):
    def test_blocked_position_and_roster_guards(self) -> None:
        for raw in pair("Clutter"):
            block = raw[raw.index("local function blocked(pos)"):raw.index("local function bx(")]
            self.assertIn('if typeof(pos) ~= "Vector3" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then', block)
            self.assertIn("return true", block[:block.index("return true")+20])
            self.assertIn('if type(Roster.placed) == "function" then', block)
            self.assertIn('if typeof(spot) == "Vector3" and (pos - spot).Magnitude < 4.5 then', block)

if __name__ == "__main__":
    unittest.main()
