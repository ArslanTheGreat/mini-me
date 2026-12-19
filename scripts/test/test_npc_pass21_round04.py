"""NPC pass 21 round 04: TalkBox speaker name drops trailing comma, semicolon and colon"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass21Round04(unittest.TestCase):
    def test_short_name_trailing_punctuation(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function shortName"):code.index("local function stopWalk")]
            self.assertIn('cut = string.gsub(cut, "[,;:]+$", "")', block, path)
            self.assertIn('one = string.gsub(one, "[,;:]+$", "")', block, path)
        self.assertEqual(H.text(H.BETA / "client" / "TalkBox.luau"), H.text(H.MAP / "Client" / "TalkBox.luau"))
        spec = r"""
talkRemote.OnClientEvent:Fire("Marlow,", { "Tools, lanterns and a fair price in Shards." })
want(box:GetAttribute("TalkSpeaker") == "Marlow", "trailing comma stripped, got " .. tostring(box:GetAttribute("TalkSpeaker")))
talkRemote.OnClientEvent:Fire("Nell;", { "One lantern and a handful of Glimmer." })
want(box:GetAttribute("TalkSpeaker") == "Nell", "trailing semicolon stripped, got " .. tostring(box:GetAttribute("TalkSpeaker")))
talkRemote.OnClientEvent:Fire("Sedge:", { "Lumen opens the Deep Well." })
want(box:GetAttribute("TalkSpeaker") == "Sedge", "trailing colon stripped, got " .. tostring(box:GetAttribute("TalkSpeaker")))
print("PASS NPC PASS21 R4")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS21 R4", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS21 R4", out)


if __name__ == "__main__":
    unittest.main()
