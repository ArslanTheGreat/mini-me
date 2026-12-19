"""NPC pass 13 round 19: Guidance.boardPad rejects a pad Z that overflows"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass13Round19(unittest.TestCase):

    def test_boardpad_overflow(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function boardPad"):code.index("local function buildGivers")]
            self.assertIn("local padZ = bpos.Z + 4.4", block, path)
            self.assertIn("if type(padZ) ~= \"number\" or padZ ~= padZ or math.abs(padZ) == math.huge then", block, path)
            self.assertIn("pad.Position = Vector3.new(bpos.X, y, padZ)", block, path)
            self.assertNotIn("pad.Position = Vector3.new(bpos.X, y, bpos.Z + 4.4)", block, path)


if __name__ == "__main__":
    unittest.main()
