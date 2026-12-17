"""NPC pass 3 round 10: TownFolk fallback ring can clear 10 studs"""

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


class NpcPass3Round10(unittest.TestCase):
    def test_fallback_ring_reaches_ten(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            ring = code[code.index("local ring ="):code.index("for _, off in ipairs(ring)")]
            for pair in ("{ 10, 0 }", "{ -10, 0 }", "{ 0, 10 }", "{ 0, -10 }"):
                self.assertIn(pair, ring, path)
            nums = [float(v) for v in re.findall(r"-?[0-9]+(?:\.[0-9]+)?", ring)]
            self.assertGreaterEqual(max(nums), 10.0, path)
            self.assertLessEqual(min(nums), -10.0, path)
            self.assertIn("farFromOccupied(cx, cz, occupied or {})", code, path)


if __name__ == "__main__":
    unittest.main()
