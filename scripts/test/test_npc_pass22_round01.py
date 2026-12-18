"""NPC pass 22 round 01: TalkBox shortName falls back to Villager for punctuation-only long names"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass22Round01(unittest.TestCase):
    def test_short_name_punctuation_fallback(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function shortName"):code.index("local function stopWalk")]
            flat = " ".join(block.split())
            self.assertIn('if cut == "" then one = "" else one = cut .. "..." end', flat, path)
        self.assertEqual(H.text(H.BETA / "client" / "TalkBox.luau"), H.text(H.MAP / "Client" / "TalkBox.luau"))
        spec = r"""
talkRemote.OnClientEvent:Fire(string.rep(",", 20), { "Hello there." })
want(box.Visible == true, "box opens for punctuation-only speaker")
want(who.Text == "VILLAGER", "punctuation-only long name falls back to VILLAGER, got " .. tostring(who.Text))
want(box:GetAttribute("TalkSpeaker") == "Villager", "speaker attribute falls back to Villager, got " .. tostring(box:GetAttribute("TalkSpeaker")))
talkRemote.OnClientEvent:Fire("Marlow the Shopkeeper", { "Tools, lanterns and a fair price in Shards." })
want(box:GetAttribute("TalkSpeaker") == "Marlow the...", "long name still clips at a word")
print("PASS NPC PASS22 R1")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS22 R1", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS22 R1", out)


if __name__ == "__main__":
    unittest.main()
