"""NPC pass 20 round 12: NpcTalk role fallback and default have three short lines"""
import re
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass20Round12(unittest.TestCase):
    def test_role_lines_are_full(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            src = H.text(path)
            block = src[src.index("NpcTalk.LINES = {"):src.index("local ROLE_ORDER")]
            rows = re.findall(r"\t(\w+) = \{ (.*?) \},", block)
            self.assertEqual(9, len(rows), rows)
            for role, raw in rows:
                lines = re.findall(r'"([^"]+)"', raw)
                self.assertEqual(3, len(lines), (role, lines))
                self.assertEqual(len(lines), len(set(lines)), (role, lines))
                for line in lines:
                    self.assertTrue(1 <= len(line.encode("utf-8")) <= 46, line)
            default = src[src.index("NpcTalk.DEFAULT = {"):src.index("local ROLE_ORDER")]
            dlines = re.findall(r'"([^"]+)"', default)
            self.assertEqual(3, len(dlines), dlines)
            self.assertEqual(len(dlines), len(set(dlines)), dlines)
            for line in dlines:
                self.assertTrue(1 <= len(line.encode("utf-8")) <= 46, line)
        self.assertEqual(H.text(H.BETA / "server" / "NpcTalk.luau"), H.text(H.MAP / "Server" / "NpcTalk.luau"))


if __name__ == "__main__":
    unittest.main()
