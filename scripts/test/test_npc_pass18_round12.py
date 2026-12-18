"""NPC pass 18 round 12: TownFolk.clearAt rejects a non-table overlap result"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass18Round12(unittest.TestCase):

    def test_clear_at_parts_table_guard(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function clearAt"):code.index("local doors")]
            self.assertIn('if type(parts) ~= "table" then', block, path)
            self.assertIn("for _, part in ipairs(parts) do", block, path)
            self.assertIn('if type(parts) ~= "table" then\n\t\treturn false\n\tend\n\tfor _, part in ipairs(parts) do', block, path)
            self.assertNotIn("local parts = workspace:GetPartBoundsInBox(CFrame.new(x, y + 2.8, z), Vector3.new(4.2, 4.8, 4.2), params)\n\tfor _, part in ipairs(parts) do", block, path)


if __name__ == "__main__":
    unittest.main()
