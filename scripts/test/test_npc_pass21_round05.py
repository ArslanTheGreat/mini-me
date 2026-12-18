"""NPC pass 21 round 05: TalkBox hide clears TalkClear attribute"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass21Round05(unittest.TestCase):
    def test_hide_clears_talk_clear(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            hide = code[code.index("function TalkBox.hide()"):code.index("local function build()")]
            self.assertIn('box:SetAttribute("TalkClear", false)', hide, path)
        self.assertEqual(H.text(H.BETA / "client" / "TalkBox.luau"), H.text(H.MAP / "Client" / "TalkBox.luau"))
        spec = r"""
talkRemote.OnClientEvent:Fire("Marlow", { "Tools, lanterns and a fair price in Shards." })
heartbeat:Fire()
want(box:GetAttribute("TalkClear") == true, "layout flag true while open and clear")
TalkBox.hide()
want(box.Visible == false, "box hidden")
want(box:GetAttribute("TalkClear") == false, "TalkClear cleared on hide, got " .. tostring(box:GetAttribute("TalkClear")))
print("PASS NPC PASS21 R5")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS21 R5", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS21 R5", out)


if __name__ == "__main__":
    unittest.main()
