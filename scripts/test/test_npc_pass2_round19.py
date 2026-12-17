"""NPC pass 2 round 19: hidden Deep Well girls stand well clear of the portal ring and each other."""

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


class NpcPass2Round19(unittest.TestCase):
    def test_hidden_girl_spots_clear_of_portal(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            src = H.text(path)
            m = re.search(r"local spots = \{ miner = Vector3\.new\((-?\d+), 0, (-?\d+)\), fighter = Vector3\.new\((-?\d+), 0, (-?\d+)\) \}", src)
            self.assertIsNotNone(m, path)
            mx, mz, fx, fz = map(int, m.groups())
            self.assertGreaterEqual(math.dist((mx, mz), (fx, fz)), 20.0, f"girls must be >= 20 studs apart, got {(mx, mz)} and {(fx, fz)}")
            self.assertGreaterEqual(math.hypot(mx, mz), 14.0, f"miner spot must be >= 14 studs from portal centre, got {(mx, mz)}")
            self.assertGreaterEqual(math.hypot(fx, fz), 14.0, f"fighter spot must be >= 14 studs from portal centre, got {(fx, fz)}")
            self.assertGreater(mx, -fx if fx < 0 else -9999, "miner stays on the left side")
            self.assertLess(mx, 0)
            self.assertGreater(fx, 0)
        self.assertEqual(
            H.text(H.BETA / "server" / "DeepWell.luau"),
            H.text(H.MAP / "Server" / "DeepWell.luau"),
            "DeepWell BETA and map copy must match",
        )


if __name__ == "__main__":
    unittest.main()
