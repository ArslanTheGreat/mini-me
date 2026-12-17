"""NPC pass 7 round 18: TownFolk reserves walker loops before stander fallback spots"""

from __future__ import annotations

import math
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass7Round18(unittest.TestCase):

    def test_walkers_first(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            start = code[code.index("function TownFolk.start"):]
            self.assertIn("for pass = 1, 2 do", start, path)
            self.assertIn("if (pass == 1) == (cfg.loop ~= nil) then", start, path)
            self.assertLess(start.index("if (pass == 1) == (cfg.loop ~= nil) then"), start.index("local sx, sz = findSpot(cfg.x, cfg.z, occupied)"), path)


if __name__ == "__main__":
    unittest.main()
