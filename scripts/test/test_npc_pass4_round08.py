"""NPC pass 4 round 08: diagonal fallback ring"""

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


class NpcPass4Round08(unittest.TestCase):
    def test_diagonal_ring(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            ring = code[code.index("local ring ="):code.index("for _, off in ipairs(ring)")]
            for pair in ("{ 10, 10 }", "{ -10, 10 }", "{ 10, -10 }", "{ -10, -10 }"):
                self.assertIn(pair, ring, path)


if __name__ == "__main__":
    unittest.main()
