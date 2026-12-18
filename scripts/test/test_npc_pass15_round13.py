"""NPC pass 15 round 13: TownFolk.start only iterates a table cfg.loop"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass15Round13(unittest.TestCase):

    def test_start_loop_table(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function TownFolk.start"):]
            self.assertIn('if type(cfg.loop) == "table" then', block, path)
            self.assertIn("for _, wp in ipairs(cfg.loop) do", block, path)
            self.assertNotIn("if cfg.loop then", block, path)


if __name__ == "__main__":
    unittest.main()
