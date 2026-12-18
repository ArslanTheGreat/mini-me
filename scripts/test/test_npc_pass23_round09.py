"""NPC pass 23 round 09: NpcTalk.start guards each prompt property write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass23Round09(unittest.TestCase):
    def test_start_prompt_properties_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            start = code[code.index("function NpcTalk.start"):]
            flat = " ".join(start.split())
            for piece in (
                'pcall(function() prompt.ActionText = "Talk" end)',
                "pcall(function() prompt.ObjectText = NpcTalk.PROMPT end)",
                "pcall(function() prompt.HoldDuration = 0 end)",
                "pcall(function() prompt.MaxActivationDistance = NpcTalk.REACH end)",
                "pcall(function() prompt.RequiresLineOfSight = false end)",
                "pcall(function() prompt.KeyboardKeyCode = Enum.KeyCode.E end)",
                "pcall(function() prompt.Enabled = true end)",
            ):
                self.assertIn(piece, flat, path)
        self.assertEqual(H.text(H.BETA / "server" / "NpcTalk.luau"), H.text(H.MAP / "Server" / "NpcTalk.luau"))
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
local prompt = Instance.new("ProximityPrompt")
prompt.Name = "HG_TalkPrompt"
prompt.Parent = marlow
local mt = getmetatable(prompt)
local oldNew = mt.__newindex
mt.__newindex = function(t, k, v)
  if k == "ActionText" then error("bad prompt property") end
  return oldNew(t, k, v)
end
WORKSPACE_MODELS = { marlow }
local ok, dressed = pcall(function() return NpcTalk.start() end)
want(ok, "start survives a failing prompt property write: " .. tostring(dressed))
want(dressed == 1, "start still dresses the person, got " .. tostring(dressed))
want(marlow:FindFirstChild("HG_TalkPrompt") == prompt, "existing prompt is kept")
want(prompt.ObjectText == NpcTalk.PROMPT, "remaining prompt properties still apply")
want(prompt.Enabled == true, "the prompt is still enabled after a failed property write")
print("PASS NPC PASS23 R9")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS23 R9", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS23 R9", out)


if __name__ == "__main__":
    unittest.main()
