"""NPC pass 20 round 16: Deep Well buildGirl only passes string extra lines"""
import re
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass20Round16(unittest.TestCase):
    def test_buildgirl_extra_lines_are_string_checked(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            src = H.text(path)
            build = src[src.index("local function buildGirl"):src.index("DeepWell.girls = {}")]
            self.assertIn("local girlLines = { girl.line }", build, path)
            self.assertIn('if type(girl.line2) == "string" then', build, path)
            self.assertIn('if type(girl.line3) == "string" then', build, path)
            self.assertIn("table.insert(girlLines, girl.line2)", build, path)
            self.assertIn("table.insert(girlLines, girl.line3)", build, path)
            self.assertIn("lines = girlLines,", build, path)


if __name__ == "__main__":
    unittest.main()
