"""NPC pass 22 round 03: TalkBox.panelOpen guards the playerGui EdgeMenu read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass22Round03(unittest.TestCase):
    def test_panel_open_edge_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function panelOpen"):code.index("local function bindRemote")]
            flat = " ".join(block.split())
            self.assertIn('local edge = nil local okEdge, edgeValue = pcall(function() local edge = playerGui:GetAttribute("EdgeMenu") return edge end) if okEdge then edge = edgeValue end', flat, path)
            self.assertIn('local edge = playerGui:GetAttribute("EdgeMenu")', block, path)
        self.assertEqual(H.text(H.BETA / "client" / "TalkBox.luau"), H.text(H.MAP / "Client" / "TalkBox.luau"))
        spec = r"""
talkRemote.OnClientEvent:Fire("Marlow", { "Hello there." })
want(box.Visible == true, "box opens")
local original = playerGui.GetAttribute
playerGui.GetAttribute = function() error("bad edge menu") end
heartbeat:Fire()
want(box.Visible == true, "bad EdgeMenu read must not close the talk box")
playerGui.GetAttribute = original
print("PASS NPC PASS22 R3")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS22 R3", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS22 R3", out)


if __name__ == "__main__":
    unittest.main()
