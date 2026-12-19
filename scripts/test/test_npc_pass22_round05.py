"""NPC pass 22 round 05: TalkBox.place guards the layout rect read and box write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass22Round05(unittest.TestCase):
    def test_place_layout_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function place"):code.index("function TalkBox.say")]
            flat = " ".join(block.split())
            self.assertIn("local okRect, r = pcall(function() return HudLayout.talkBox(vp) end)", flat, path)
            self.assertIn("if not okRect or type(r) ~= \"table\" then return end", flat, path)
            self.assertIn('pcall(function() box.Position = UDim2.fromOffset(r.x, r.y) box.Size = UDim2.fromOffset(r.w, r.h) box:SetAttribute("TalkRect", string.format("%d,%d,%d,%d", r.x, r.y, r.w, r.h)) end)', flat, path)
        self.assertEqual(H.text(H.BETA / "client" / "TalkBox.luau"), H.text(H.MAP / "Client" / "TalkBox.luau"))
        spec = r"""
local original = HudLayout.talkBox
HudLayout.talkBox = function() error("bad layout rect") end
talkRemote.OnClientEvent:Fire("Marlow", { "Hello there." })
want(box.Visible == true, "box still opens when the layout rect fails")
want(who.Text == "MARLOW", "speaker name still shows")
HudLayout.talkBox = original
print("PASS NPC PASS22 R5")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS22 R5", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS22 R5", out)


if __name__ == "__main__":
    unittest.main()
