"""NPC pass 18 round 17: NpcTalk.start closed handler guards the said IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass18Round17(unittest.TestCase):

    def test_closed_handler_said_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            # Pass 19 round 11: guarded connect keeps the handler body; slice from the guarded return line.
            block = code[code.index("return remote.OnServerEvent:Connect(function(player, action)"):code.index("local dressed, prompts, totalPrompts = 0, 0, 0")]
            self.assertIn("local okSaid, isSaid = pcall(function()", block, path)
            self.assertIn('return said:IsA("StringValue")', block, path)
            self.assertIn("if said and okSaid and isSaid then", block, path)
            self.assertNotIn('if said and said:IsA("StringValue") then', block, path)


if __name__ == "__main__":
    unittest.main()
