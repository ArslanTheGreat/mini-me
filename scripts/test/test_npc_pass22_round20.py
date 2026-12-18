"""NPC pass 22 round 20: DeepWell.buildGirl keeps the first dialog line a string"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass22Round20(unittest.TestCase):
    def test_buildgirl_first_line_string(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            src = H.text(path)
            build = src[src.index("local function buildGirl"):src.index("DeepWell.girls = {}")]
            flat = " ".join(H.code_only(build).split())
            self.assertIn('local girlLines = { girl.line } if type(girlLines[1]) ~= "string" then girlLines[1] = "" end', flat, path)
            self.assertIn("if type(girl.line2) == \"string\" then table.insert(girlLines, girl.line2) end", flat, path)
            self.assertIn("if type(girl.line3) == \"string\" then table.insert(girlLines, girl.line3) end", flat, path)
        self.assertEqual(H.text(H.BETA / "server" / "DeepWell.luau"), H.text(H.MAP / "Server" / "DeepWell.luau"))


if __name__ == "__main__":
    unittest.main()
