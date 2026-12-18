"""NPC pass 29 round 12: People build guards humanoid display writes inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass29Round12(unittest.TestCase):
    def test_round12_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                block = code[code.index('function People.build'):code.index('local function rigOf')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() humanoid.DisplayName = if shownName and shownName ~= "" then shownName else idText humanoid.NameDisplayDistance = 0 humanoid.HealthDisplayDistance = 0 end)', flat, path)

if __name__ == "__main__":
    unittest.main()
