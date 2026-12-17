"""NPC pass 1 round 8: TownFolk needs solid ground and a clear spot, no blind fallback."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass1Round08(unittest.TestCase):
    def test_townfolk_floor_and_spot_guards(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            src = H.text(path)
            code = H.code_only(src)
            self.assertIn("params.RespectCanCollide = true", code, path)
            self.assertNotIn("or 0", code, "no blind y=0 fallback for missing floor")
            self.assertIn("return nil, nil", code, "findSpot must return nil when no clear spot exists")
            self.assertIn("if not floorY then", code, "start must skip a person with no floor")
            floor = code[code.index("local function floorAt"):code.index("local function clearAt")]
            self.assertIn("x ~= x", floor)
            self.assertIn("math.abs(x) == math.huge", floor)
            clear = code[code.index("local function clearAt"):code.index("local doors")]
            self.assertIn("z ~= z", clear)
            self.assertIn("part.CanCollide", clear)
            self.assertIn("part.Transparency", clear)
            find = code[code.index("local function findSpot"):code.index("function TownFolk.start()")]
            self.assertIn("return nil, nil", find)


if __name__ == "__main__":
    unittest.main()
