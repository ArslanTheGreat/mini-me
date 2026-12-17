"""NPC pass 1 round 14: manual close clears server memory, next press reopens fresh lines."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass1Round14(unittest.TestCase):
    def test_talkbox_and_npctalk_close_handshake(self) -> None:
        box_src = H.text(H.BETA / "client" / "TalkBox.luau")
        talk = H.text(H.BETA / "server" / "NpcTalk.luau")
        box_code = H.code_only(box_src)
        talk_code = H.code_only(talk)
        self.assertIn("local remote = nil", box_code)
        self.assertLess(box_code.index("local remote = nil"), box_code.index("function TalkBox.hide()"))
        hide = box_code[box_code.index("function TalkBox.hide()"):box_code.index("local function build()")]
        self.assertIn('remote:FireServer("closed")', hide)
        self.assertIn("pcall(function()", hide)
        self.assertIn("remote.OnServerEvent:Connect(function(player, action)", talk_code)
        self.assertIn('if action == "closed" then', talk_code)
        self.assertIn("last[player] = nil", talk_code)

        box_spec = r"""
talkRemote.OnClientEvent:Fire("Marlow", { "Tools, lanterns and a fair price in Shards." })
want(box.Visible == true, "the talk box opens")
want(who.Text == "MARLOW", "the box shows the revealed name")
TalkBox.hide()
want(talkRemote.sent[#talkRemote.sent] == "closed", "manual close tells the server")
want(box.Visible == false, "the talk box is closed")
print("PASS NPC PASS1 R14 BOX")
"""
        code_run, out = H.run_luau(H.talkbox_shim(), box_src, box_spec, "PASS NPC PASS1 R14 BOX", "return TalkBox")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS1 R14 BOX", out)

        talk_spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester" }
NpcTalk.start()
local prompt = marlow:FindFirstChild("HG_TalkPrompt")
prompt.Triggered:Fire(player)
want(#SENT == 1 and #SENT[1].lines >= 1, "first press opens lines")
local remote = ReplicatedStorage:FindFirstChild("HG_Talk")
remote.OnServerEvent:Fire(player, "closed")
prompt.Triggered:Fire(player)
want(#SENT == 2, "press after manual close reopens")
want(#SENT[2].lines >= 1, "reopen sends fresh lines, not an empty close")
NOW = 11
prompt.Triggered:Fire(player)
want(#SENT == 3 and #SENT[3].lines == 0, "second press inside window closes with empty lines")
print("PASS NPC PASS1 R14 TALK")
"""
        code_run, out = H.run_luau(H.NPC_SHIM, talk, talk_spec, "PASS NPC PASS1 R14 TALK", "return NpcTalk")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS1 R14 TALK", out)


if __name__ == "__main__":
    unittest.main()
