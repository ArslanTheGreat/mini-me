"""NPC pass 15 round 14: NpcTalk.nameFor guards a non-string model Name"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass15Round14(unittest.TestCase):

    def test_namefor_name_string(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function nameFor"):code.index("local function lastLineFor")]
            self.assertIn("local rawName = model.Name", block, path)
            self.assertIn('if type(rawName) ~= "string" then', block, path)
            self.assertIn("rawName = NpcTalk.PROMPT", block, path)
            self.assertIn('local label = string.gsub(rawName, "^Person_", "")', block, path)


if __name__ == "__main__":
    unittest.main()
