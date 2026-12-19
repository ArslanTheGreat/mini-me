"""NPC pass 14 round 18: DeepWell.push sanitizes a corrupt lastDust before the threshold test"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass14Round18(unittest.TestCase):

    def test_push_last_dust_guard(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function push"):code.index("function DeepWell.state")]
            self.assertIn("local before = p.lastDust", block, path)
            self.assertIn('if type(before) ~= "number" or before ~= before or math.abs(before) == math.huge then', block, path)
            self.assertIn("before = 0", block, path)
            self.assertNotIn("local before = p.lastDust or 0", block, path)


if __name__ == "__main__":
    unittest.main()
