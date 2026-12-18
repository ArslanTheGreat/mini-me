"""NPC pass 14 round 08: TownFolk.start reads cfg.look only when it is a table"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass14Round08(unittest.TestCase):

    def test_look_table_guard(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local safeLook"):code.index("local spot = Vector3.new(x, floorY + 3.0, z)")]
            self.assertIn('local safeLook = if type(cfg.look) == "table" then cfg.look else nil', block, path)
            self.assertIn("local lookX = safeLook and safeLook.X", block, path)
            self.assertIn("local lookZ = safeLook and safeLook.Z", block, path)
            self.assertNotIn("local lookX = cfg.look and cfg.look.X", block, path)


if __name__ == "__main__":
    unittest.main()
