"""NPC pass 22 round 17: NpcTalk orphan prompt cleanup guards parent reads, attributes and destroy"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass22Round17(unittest.TestCase):
    def test_orphan_cleanup_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            start = code[code.index("function NpcTalk.start"):]
            flat = " ".join(start.split())
            self.assertIn('local okParent, parent = pcall(function() return item.Parent end)', flat, path)
            self.assertIn("if parent and not isPerson(parent) then", start, path)
            self.assertIn('local okDressed, dressed = pcall(function() if parent:GetAttribute("HG_TalkDressed") == true then return true end return false end)', flat, path)
            self.assertIn('if okDressed and dressed then', flat, path)
            self.assertIn('pcall(function() parent:SetAttribute("HG_TalkDressed", nil) end)', flat, path)
            self.assertIn("pcall(function() item:Destroy() end)", flat, path)
            self.assertLess(start.index("pcall(function()\n\t\t\titem:Destroy()"), start.index('workspace:SetAttribute("HG_TalkPrompts"'), path)
        self.assertEqual(H.text(H.BETA / "server" / "NpcTalk.luau"), H.text(H.MAP / "Server" / "NpcTalk.luau"))
        spec = r"""
local folder = Instance.new("Folder")
folder.Name = "Extras"
folder.Parent = { _children = {} }
local orphan = Instance.new("ProximityPrompt")
orphan.Name = "HG_TalkPrompt"
orphan.Parent = folder
folder.GetAttribute = function() error("bad orphan attribute") end
orphan.Destroy = function() error("bad orphan destroy") end
WORKSPACE_MODELS = { orphan }
local dressed = NpcTalk.start()
want(dressed == 0, "start returns zero dressed, got " .. tostring(dressed))
want(workspace:GetAttribute("HG_TalkPrompts") == 0, "no prompts are counted")
print("PASS NPC PASS22 R17")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS22 R17", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS22 R17", out)


if __name__ == "__main__":
    unittest.main()
