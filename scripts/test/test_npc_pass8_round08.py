"""NPC pass 8 round 08: player leaving talk clears line and hold"""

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


class NpcPass8Round08(unittest.TestCase):

    def test_player_leaving_clears(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            leaving = code[code.index("Players.PlayerRemoving:Connect"):code.index("remote.OnServerEvent:Connect")]
            self.assertIn('releaseHold(player, previous.who)', leaving, path)
            self.assertIn('releaseStaleTalks(player, nil)', leaving, path)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
marlow.Parent = {}
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester", UserId = 101 }
NpcTalk.start()
marlow:FindFirstChild("HG_TalkPrompt").Triggered:Fire(player)
local said = marlow:FindFirstChild("HG_LastLine")
want(said ~= nil and said.Value ~= "", "talk stores last line")
want(marlow:GetAttribute("HG_TalkHold") ~= nil, "talk sets hold")
Players.PlayerRemoving:Fire(player)
want(said.Value == "", "player leaving clears last line, got " .. tostring(said.Value))
want(marlow:GetAttribute("HG_TalkHold") == nil, "player leaving clears hold")
marlow:FindFirstChild("HG_TalkPrompt").Triggered:Fire(player)
want(#SENT == 2 and #SENT[2].lines >= 1, "talk after leaving opens fresh lines")
print("PASS NPC PASS8 R8")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS8 R8", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS8 R8", out)


if __name__ == "__main__":
    unittest.main()
