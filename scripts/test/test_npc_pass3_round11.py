"""NPC pass 3 round 11: walker loops reserve their points against later people"""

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


class NpcPass3Round11(unittest.TestCase):
    def test_loops_recorded_in_occupied(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            start = code[code.index("function TownFolk.start"):]
            at = start.rfind("if cfg.loop and loopPath then")
            snippet = start[at:at + 320]
            self.assertIn("for _, wp in ipairs(loopPath) do", snippet, path)
            self.assertIn("table.insert(occupied, { x = wp.X, z = wp.Z })", snippet, path)
            self.assertNotIn("if not cfg.loop then", snippet, path)


if __name__ == "__main__":
    unittest.main()
