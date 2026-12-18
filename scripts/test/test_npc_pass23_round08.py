"""NPC pass 23 round 08: NpcTalk.start guards the workspace talk attribute writes inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass23Round08(unittest.TestCase):
    def test_start_workspace_attrs_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            start = code[code.index("function NpcTalk.start"):]
            flat = " ".join(start.split())
            self.assertIn('pcall(function() workspace:SetAttribute("HG_TalkPrompts", totalPrompts) workspace:SetAttribute("HG_TalkClosed", closed) end)', flat, path)
        self.assertEqual(H.text(H.BETA / "server" / "NpcTalk.luau"), H.text(H.MAP / "Server" / "NpcTalk.luau"))
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
WORKSPACE_MODELS = { marlow }
local original = workspace.SetAttribute
workspace.SetAttribute = function() error("bad workspace attribute") end
local ok, dressed = pcall(function() return NpcTalk.start() end)
workspace.SetAttribute = original
want(ok, "start survives a failing workspace attribute write: " .. tostring(dressed))
want(dressed == 1, "start still dresses the person, got " .. tostring(dressed))
want(marlow:FindFirstChild("HG_TalkPrompt") ~= nil, "prompt exists after a failed workspace attribute write")
print("PASS NPC PASS23 R8")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS23 R8", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS23 R8", out)


if __name__ == "__main__":
    unittest.main()
