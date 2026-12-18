"""NPC pass 12 round 06: TownFolk.clearOfDoors rejects non-finite input coordinates"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass12Round06(unittest.TestCase):

    def test_round(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function clearOfDoors"):code.index("local MIN_SPOT")]
            self.assertIn('if type(x) ~= "number" or type(z) ~= "number" or x ~= x or z ~= z', block, path)
            self.assertIn("math.abs(x) == math.huge or math.abs(z) == math.huge then", block, path)
            self.assertNotIn("local function clearOfDoors(x: number, z: number): boolean\n\tfor _, d in ipairs(doors) do", code, path)


if __name__ == "__main__":
    unittest.main()
