"""NPC pass 21 round 09: NpcTalk nameFor guards the PersonName attribute read"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass21Round09(unittest.TestCase):
    def test_name_for_attribute_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function nameFor"):code.index("local function lastLineFor")]
            self.assertIn("local okAttr, attr = pcall(function()", block, path)
            self.assertIn('return model:GetAttribute("PersonName")', block, path)
            self.assertIn("if not okAttr then", block, path)
        self.assertEqual(H.text(H.BETA / "server" / "NpcTalk.luau"), H.text(H.MAP / "Server" / "NpcTalk.luau"))
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester" }
NpcTalk.start()
local original = marlow.GetAttribute
function marlow:GetAttribute(k)
  if k == "PersonName" then error("bad attribute") end
  return original(self, k)
end
marlow:FindFirstChild("HG_TalkPrompt").Triggered:Fire(player)
want(#SENT == 1 and SENT[1].name == "Marlow", "name falls back to display name, got " .. tostring(SENT[1] and SENT[1].name))
print("PASS NPC PASS21 R9")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS21 R9", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS21 R9", out)


if __name__ == "__main__":
    unittest.main()
