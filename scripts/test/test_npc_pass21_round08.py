"""NPC pass 21 round 08: NpcTalk clipLine measures UTF-8 characters, not bytes"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass21Round08(unittest.TestCase):
    def test_clip_line_utf8_length(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function lineTooLong"):code.index("local function customLinesFor")]
            self.assertIn("if lineTooLong(line, NpcTalk.MAX_LINE) then", block, path)
            self.assertIn("local cut = clipLineChars(line, NpcTalk.MAX_LINE - 1)", block, path)
            self.assertIn("if not lineTooLong(line, NpcTalk.MAX_LINE) then", block, path)
            self.assertNotIn("if #line > NpcTalk.MAX_LINE then", block, path)
        self.assertEqual(H.text(H.BETA / "server" / "NpcTalk.luau"), H.text(H.MAP / "Server" / "NpcTalk.luau"))
        spec = r"""
local model = makeModel("Person_shopkeeper", "Marlow", "Marlow")
local name = string.rep("é", 30)
model:SetAttribute("PersonLine", name)
local lines = NpcTalk.linesFor("Person_shopkeeper", model)
want(#lines == 1 and lines[1] == name, "30 utf8 chars are not longer than 46 and must not clip")
print("PASS NPC PASS21 R8")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS21 R8", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS21 R8", out)


if __name__ == "__main__":
    unittest.main()
