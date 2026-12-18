"""NPC pass 22 round 04: TalkBox.panelOpen guards the panel descendant scan inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass22Round04(unittest.TestCase):
    def test_panel_open_scan_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function panelOpen"):code.index("local function bindRemote")]
            flat = " ".join(block.split())
            self.assertIn("local okPanel, open = pcall(function() for _, child in ipairs(gui:GetDescendants()) do", flat, path)
            self.assertIn("if okPanel and open then return true end", flat, path)
            self.assertIn('if okChild and isChild and child.Visible and tallEnough(child) then', flat, path)
        self.assertEqual(H.text(H.BETA / "client" / "TalkBox.luau"), H.text(H.MAP / "Client" / "TalkBox.luau"))
        spec = r"""
talkRemote.OnClientEvent:Fire("Marlow", { "Hello there." })
want(box.Visible == true, "box opens")
local bag = Instance.new("ScreenGui", "HG_Bag")
bag.Parent = playerGui
bag.GetDescendants = function() error("bad panel scan") end
heartbeat:Fire()
want(box.Visible == true, "bad panel descendant scan must not close the talk box")
print("PASS NPC PASS22 R4")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS22 R4", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS22 R4", out)


if __name__ == "__main__":
    unittest.main()
