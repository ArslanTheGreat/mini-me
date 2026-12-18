"""NPC pass 21 round 03: TalkBox long speaker name breaks at a word boundary"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass21Round03(unittest.TestCase):
    def test_short_name_word_boundary(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function shortName"):code.index("local function stopWalk")]
            self.assertIn('local space = string.match(cut, "^(.*)%s")', block, path)
            self.assertIn("if space and #space > 0 then", block, path)
        self.assertEqual(H.text(H.BETA / "client" / "TalkBox.luau"), H.text(H.MAP / "Client" / "TalkBox.luau"))
        spec = r"""
talkRemote.OnClientEvent:Fire("Marlow the Shopkeeper", { "Tools, lanterns and a fair price in Shards." })
want(box.Visible == true, "box opens")
want(box:GetAttribute("TalkSpeaker") == "Marlow the...", "long name breaks at a word, got " .. tostring(box:GetAttribute("TalkSpeaker")))
want(who.Text == "MARLOW THE...", "shown name matches clipped speaker, got " .. tostring(who.Text))
print("PASS NPC PASS21 R3")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS21 R3", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS21 R3", out)


if __name__ == "__main__":
    unittest.main()
