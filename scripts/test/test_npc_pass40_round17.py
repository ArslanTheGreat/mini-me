"""NPC pass 40 round 17: DeepWell.push guards the collection part insert inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass40Round17(unittest.TestCase):
    def test_round17_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function push'):code.index('function DeepWell.state')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() table.insert(parts, girl.id .. ":" .. tostring(collection[girl.id] or 0)) end)', flat, path)
                self.assertIn('table.insert(parts, girl.id .. ":" .. tostring(collection[girl.id] or 0))', block, path)
                self.assertIn('local parts = {}', block, path)


if __name__ == "__main__":
    unittest.main()
