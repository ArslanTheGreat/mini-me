"""NPC pass 19 round 07: NpcTalk triggered handler guards the oldSaid IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass19Round07(unittest.TestCase):

    def test_old_said_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("prompt.Triggered:Connect(function(player)"):code.index("dressed += 1")]
            self.assertIn("local okOld, isOld = pcall(function()", block, path)
            self.assertIn('return oldSaid:IsA("StringValue")', block, path)
            self.assertIn("if oldSaid and okOld and isOld and not oldBusy then", block, path)
            self.assertNotIn('if oldSaid and oldSaid:IsA("StringValue") then', block, path)


if __name__ == "__main__":
    unittest.main()
