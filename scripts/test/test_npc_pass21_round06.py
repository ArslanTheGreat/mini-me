"""NPC pass 21 round 06: nested talk prompt is moved onto the model and extras destroyed"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass21Round06(unittest.TestCase):
    def test_nested_prompt_reused(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            start = code[code.index("function NpcTalk.start"):]
            self.assertIn('if d ~= prompt and d.Name == "HG_TalkPrompt" then', start, path)
            self.assertIn("local okDesc, desc = pcall(function()", start, path)
            self.assertIn("for _, d in ipairs(desc) do", start, path)
            self.assertIn("d.Parent = model", start, path)
        self.assertEqual(H.text(H.BETA / "server" / "NpcTalk.luau"), H.text(H.MAP / "Server" / "NpcTalk.luau"))
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
local holder = Instance.new("Folder")
holder.Name = "Extras"
holder.Parent = marlow
local nested = Instance.new("ProximityPrompt")
nested.Name = "HG_TalkPrompt"
nested.Parent = holder
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester" }
NpcTalk.start()
local prompts = 0
for _, d in ipairs(marlow:GetDescendants()) do
  if d.Name == "HG_TalkPrompt" then prompts += 1 end
end
want(prompts == 1, "exactly one prompt under the model, got " .. tostring(prompts))
want(marlow:FindFirstChild("HG_TalkPrompt") == nested, "nested prompt moved to the model")
want(workspace:GetAttribute("HG_TalkPrompts") == 1, "prompt counter counts the reused prompt")
nested.Triggered:Fire(player)
want(#SENT == 1 and SENT[1].name == "Marlow", "moved prompt talks")
print("PASS NPC PASS21 R6")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS21 R6", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS21 R6", out)


if __name__ == "__main__":
    unittest.main()
