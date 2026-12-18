"""NPC pass 12 round 07: TownFolk.clearOfDoors reads door Position and Size inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass12Round07(unittest.TestCase):

    def test_round(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function clearOfDoors"):code.index("local MIN_SPOT")]
            self.assertIn("local ok, pos, size = pcall(function()", block, path)
            self.assertIn("return d.Position, d.Size", block, path)
            self.assertIn("local okFields, px, pz, sx, sz = pcall(function()", block, path)
            self.assertIn("return pos.X, pos.Z, size.X, size.Z", block, path)


if __name__ == "__main__":
    unittest.main()
