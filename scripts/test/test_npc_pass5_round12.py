"""NPC pass 5 round 12: fallback ring fills the 7.5 gap"""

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


class NpcPass5Round12(unittest.TestCase):

    def test_ring_75(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            ring = code[code.index("local ring ="):code.index("for _, off in ipairs(ring)")]
            for pair in ("{ 7.5, 0 }", "{ -7.5, 0 }", "{ 0, 7.5 }", "{ 0, -7.5 }",
                         "{ 7.5, 7.5 }", "{ -7.5, 7.5 }", "{ 7.5, -7.5 }", "{ -7.5, -7.5 }"):
                self.assertIn(pair, ring, path)
            self.assertIn("{ 10, 0 }", ring, path)
            self.assertIn("farFromOccupied(cx, cz, occupied or {})", code, path)


if __name__ == "__main__":
    unittest.main()
