"""NPC pass 30 round 07: People build guards descendant fetch inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass30Round07(unittest.TestCase):
    def test_round07_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.build'):code.index('local function rigOf')]
                flat = " ".join(block.split())
                self.assertEqual(flat.count('pcall(function() warn("[People] R6 rig failed for " .. tostring(idText) .. ": " .. tostring(model)) end)'), 2, path)

if __name__ == "__main__":
    unittest.main()
