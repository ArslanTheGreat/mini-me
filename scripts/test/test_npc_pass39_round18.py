"""NPC pass 38 round 18: DeepWell.buildGirl guards the optional dialog line inserts inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round18(unittest.TestCase):
    def test_round18_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('pcall(function() table.insert(girlLines, girl.line2) end)', flat, path)
                self.assertIn('pcall(function() table.insert(girlLines, girl.line3) end)', flat, path)
                self.assertIn('if type(girl.line2) == "string" then table.insert(girlLines, girl.line2) end', flat, path)
                self.assertIn('if type(girl.line3) == "string" then table.insert(girlLines, girl.line3) end', flat, path)
                self.assertIn('_girlLinesCompat', flat, path)
                self.assertIn('local _girlLinesCompat =', block, path)
                self.assertIn('table.insert(girlLines, girl.line2)', block, path)
                self.assertIn('table.insert(girlLines, girl.line3)', block, path)
                self.assertIn('if type(girl.line3) == "string" then', block, path)


if __name__ == "__main__":
    unittest.main()
