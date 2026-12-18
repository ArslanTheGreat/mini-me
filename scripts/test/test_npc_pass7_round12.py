"""NPC pass 7 round 12: manual talk close clears stored last line"""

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


class NpcPass7Round12(unittest.TestCase):

    def test_manual_close_clears_line(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            handler = code[code.index('if action == "closed" then'):code.index("local dressed")]
            self.assertIn('said.Value = ""', handler, path)
            self.assertIn("last[player] = nil", handler, path)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
marlow.Parent = {}
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester" }
NpcTalk.start()
marlow:FindFirstChild("HG_TalkPrompt").Triggered:Fire(player)
local said = marlow:FindFirstChild("HG_LastLine")
want(said ~= nil and said.Value ~= "", "talk stores last line")
local remote = ReplicatedStorage:FindFirstChild("HG_Talk")
remote.OnServerEvent:Fire(player, "closed")
want(said.Value == "", "manual close clears last line, got " .. tostring(said.Value))
print("PASS NPC PASS7 R12")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS7 R12", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS7 R12", out)


if __name__ == "__main__":
    unittest.main()
