"""NPC pass 18 round 14: DeepWell.spawnGirls guards a non-table GIRLS list and entry"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass18Round14(unittest.TestCase):

    def test_spawn_girls_table_guard(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function spawnGirls"):code.index("function DeepWell.pulse")]
            self.assertIn('local girls = if type(DeepWell.GIRLS) == "table" then DeepWell.GIRLS else {}', block, path)
            self.assertIn("for _, girl in ipairs(girls) do", block, path)
            self.assertIn('if type(girl) ~= "table" or type(girl.id) ~= "string" then', block, path)
            self.assertNotIn("for _, girl in ipairs(DeepWell.GIRLS) do", block, path)


if __name__ == "__main__":
    unittest.main()
