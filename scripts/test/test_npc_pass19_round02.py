"""NPC pass 19 round 02: People.animateIdle reads the root Position inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass19Round02(unittest.TestCase):

    def test_animate_idle_root_position_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function animateIdle"):code.index("local function animateWalk")]
            self.assertIn("local okPos, pos = pcall(function()", block, path)
            self.assertIn("return entry.root.Position", block, path)
            self.assertIn("if okPos and pos and finite(pos.X) and finite(pos.Y) and finite(pos.Z) then", block, path)
            self.assertNotIn("local pos = entry.root.Position", block, path)


if __name__ == "__main__":
    unittest.main()
