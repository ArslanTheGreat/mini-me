"""NPC pass 38 round 13: People.build guards first malformed cfg warn inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round13(unittest.TestCase):
    def test_round13_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.build'):code.index('local function place')]
                flat = " ".join(block.split())
                self.assertIn('if type(cfg) ~= "table" or type(cfg.id) ~= "string" then pcall(function() warn("[People] refused a missing or malformed person cfg") end) return nil end', flat, path)


if __name__ == "__main__":
    unittest.main()
