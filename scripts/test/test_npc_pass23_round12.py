"""NPC pass 23 round 12: NpcTalk PlayerRemoving handler guards said clear and talk hold clear inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass23Round12(unittest.TestCase):
    def test_player_removing_handler_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("Players.PlayerRemoving:Connect(function(player)"):code.index("remote.OnServerEvent:Connect(function(player, action)")]
            flat = " ".join(block.split())
            self.assertIn('pcall(function() said.Value = "" end)', flat, path)
            self.assertIn('pcall(function() previous.who:SetAttribute("HG_TalkHold", nil) end)', flat, path)
            self.assertIn("Players.PlayerRemoving:Connect(function(player)", block, path)
        self.assertEqual(H.text(H.BETA / "server" / "NpcTalk.luau"), H.text(H.MAP / "Server" / "NpcTalk.luau"))
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
marlow.Parent = { _children = {} }
WORKSPACE_MODELS = { marlow }
NpcTalk.start()
local prompt = marlow:FindFirstChild("HG_TalkPrompt")
local player = { Name = "Tester" }
prompt.Triggered:Fire(player)
local said = marlow:FindFirstChild("HG_LastLine")
want(said ~= nil, "HG_LastLine exists after the first press")
local mt = getmetatable(said)
local oldNew = mt.__newindex
mt.__newindex = function(t, k, v)
  if k == "Value" then error("bad said clear") end
  return oldNew(t, k, v)
end
rawset(said, "Value", nil)
local ok, err = pcall(function() Players.PlayerRemoving:Fire(player) end)
want(ok, "player removal survives a failing said clear: " .. tostring(err))
print("PASS NPC PASS23 R12")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS23 R12", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS23 R12", out)


if __name__ == "__main__":
    unittest.main()
