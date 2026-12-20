"""NPC pass 23 round 10: NpcTalk second-press close guards said clear and attribute writes inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass23Round10(unittest.TestCase):
    def test_second_press_close_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("if previous and previous.who == model and recent"):code.index("if previous and previous.who and previous.who ~= model")]
            flat = " ".join(block.split())
            self.assertIn('pcall(function() releaseHold(player, model) end)', flat, path)
            self.assertIn('releaseHold(player, model)', flat, path)
            self.assertIn('pcall(function() model:SetAttribute("HG_TalkClosed", safeCount(model:GetAttribute("HG_TalkClosed")) + 1) end)', flat, path)
            self.assertIn('pcall(function() workspace:SetAttribute("HG_TalkClosed", closed) end)', flat, path)
        self.assertEqual(H.text(H.BETA / "server" / "NpcTalk.luau"), H.text(H.MAP / "Server" / "NpcTalk.luau"))
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
marlow.Parent = { _children = {} }
WORKSPACE_MODELS = { marlow }
NpcTalk.start()
local prompt = marlow:FindFirstChild("HG_TalkPrompt")
local player = { Name = "Tester", UserId = 101 }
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
NOW = 11
local ok, err = pcall(function() prompt.Triggered:Fire(player) end)
want(ok, "second press survives a failing said clear: " .. tostring(err))
want(marlow:GetAttribute("HG_TalkClosed") == 1, "close count still increments, got " .. tostring(marlow:GetAttribute("HG_TalkClosed")))
print("PASS NPC PASS23 R10")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS23 R10", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS23 R10", out)


if __name__ == "__main__":
    unittest.main()
