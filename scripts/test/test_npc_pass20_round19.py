"""NPC pass 20 round 19: NpcTalk lastLineFor guards creating and attaching HG_LastLine"""
import re
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass20Round19(unittest.TestCase):
    def test_last_line_attach_is_guarded(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function lastLineFor"):code.index("local started = false")]
            self.assertIn("local okMake, made = pcall(function()", block, path)
            self.assertIn("fresh.Parent = model", block, path)
            self.assertIn("return fresh", block, path)
            self.assertIn("said.Value = table.concat(lines", code[code.index("prompt.Triggered:Connect"):], path)


if __name__ == "__main__":
    unittest.main()
