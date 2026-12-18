"""NPC pass 22 round 15: NpcTalk.nameFor guards the fallback model Name read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass22Round15(unittest.TestCase):
    def test_namefor_raw_name_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function nameFor"):code.index("local function lastLineFor")]
            flat = " ".join(block.split())
            self.assertIn("local okName, rawName = pcall(function() local rawName = model.Name return rawName end)", flat, path)
            self.assertIn("if not okName then rawName = nil end", flat, path)
            self.assertIn("if type(rawName) ~= \"string\" then rawName = NpcTalk.PROMPT end", flat, path)
        self.assertEqual(H.text(H.BETA / "server" / "NpcTalk.luau"), H.text(H.MAP / "Server" / "NpcTalk.luau"))


if __name__ == "__main__":
    unittest.main()
