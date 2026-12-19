"""NPC pass 15 round 06: People.place reads foot Size and Position inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass15Round06(unittest.TestCase):

    def test_place_foot_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function place"):code.index("local function untrack")]
            self.assertIn("local okFoot, sizeY, footY = pcall(function()", block, path)
            self.assertIn("return foot.Size and foot.Size.Y, foot.Position.Y", block, path)
            self.assertIn("local feetY = footY - sizeY / 2", block, path)
            self.assertNotIn("local sizeY = foot.Size and foot.Size.Y", block, path)


if __name__ == "__main__":
    unittest.main()
