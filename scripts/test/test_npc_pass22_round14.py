"""NPC pass 22 round 14: NpcTalk.start guards the HG_TalkDressed attribute write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass22Round14(unittest.TestCase):
    def test_start_dressed_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            start = code[code.index("function NpcTalk.start"):]
            flat = " ".join(start.split())
            self.assertIn('pcall(function() model:SetAttribute("HG_TalkDressed", true) end)', flat, path)
        self.assertEqual(H.text(H.BETA / "server" / "NpcTalk.luau"), H.text(H.MAP / "Server" / "NpcTalk.luau"))
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
WORKSPACE_MODELS = { marlow }
local original = marlow.SetAttribute
marlow.SetAttribute = function(self, k, v)
  if k == "HG_TalkDressed" then error("bad dressed attribute") end
  return original(self, k, v)
end
local dressed = NpcTalk.start()
want(dressed == 1, "start still dresses the person, got " .. tostring(dressed))
want(marlow:FindFirstChild("HG_TalkPrompt") ~= nil, "prompt still exists after a failed dressed write")
want(workspace:GetAttribute("HG_TalkPrompts") == 1, "prompt count is one")
print("PASS NPC PASS22 R14")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS22 R14", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS22 R14", out)


if __name__ == "__main__":
    unittest.main()
