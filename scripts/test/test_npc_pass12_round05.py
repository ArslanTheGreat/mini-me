"""NPC pass 12 round 05: TownFolk.start rejects a zero-length look target"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass12Round05(unittest.TestCase):

    def test_round(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local lookX = cfg.look and cfg.look.X"):code.index("local spot = Vector3.new(x, floorY + 3.0, z)")]
            self.assertIn("local lookDX, lookDZ = lookX - x, lookZ - z", block, path)
            self.assertIn("(lookDX * lookDX + lookDZ * lookDZ) < 0.000001 then", block, path)
            self.assertIn("lookX, lookZ = x - 1, z", block, path)


if __name__ == "__main__":
    unittest.main()
