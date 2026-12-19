"""NPC pass 20 round 10: Deep Well girls get a three-line dialog exchange"""
import re
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass20Round10(unittest.TestCase):
    def test_girls_have_three_short_lines(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            src = H.text(path)
            girls = src[src.index("DeepWell.GIRLS = {"):src.index("local STORE")]
            for ident in ("miner", "fighter"):
                block = re.search(rf'id = "{ident}".*?line3 = "([^"]+)"', girls, re.S)
                self.assertIsNotNone(block, ident)
                row = re.search(rf'id = "{ident}".*?accent =', girls, re.S).group(0)
                lines = [re.search(rf'{key} = "([^"]+)"', row).group(1) for key in ("line", "line2", "line3")]
                self.assertEqual(3, len(lines), lines)
                self.assertEqual(len(lines), len(set(lines)), lines)
                for line in lines:
                    self.assertTrue(1 <= len(line.encode("utf-8")) <= 46, line)
            build = src[src.index("local function buildGirl"):src.index("DeepWell.girls = {}")]
            self.assertIn("girl.line2", build, path)
            self.assertIn("girl.line3", build, path)
        self.assertEqual(H.text(H.BETA / "server" / "DeepWell.luau"), H.text(H.MAP / "Server" / "DeepWell.luau"))


if __name__ == "__main__":
    unittest.main()
