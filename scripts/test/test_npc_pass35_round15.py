"""NPC pass 35 round 15: People.build guards area trim call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass35Round15(unittest.TestCase):
    def test_round15_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.build'):code.index('local function place')]
                flat = " ".join(block.split())
                self.assertIn('local okArea, areaText = pcall(function() if type(cfg.area) == "string" then trimmed(cfg.area) else nil end)', flat, path)
                self.assertIn('if okArea then areaName = areaText end', flat, path)

if __name__ == "__main__":
    unittest.main()
