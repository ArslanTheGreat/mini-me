"""NPC pass 38 round 09: People.build guards the malformed cfg warn inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round09(unittest.TestCase):
    def test_round09_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.build'):code.index('local function rigOf')]
                flat = " ".join(block.split())
                self.assertIn('if type(cfg) ~= "table" or type(cfg.id) ~= "string" then pcall(function() warn("[People] refused a missing or malformed person cfg") end) return nil end', flat, path)
                self.assertIn('warn("[People] refused a missing or malformed person cfg")', block, path)
                self.assertIn('if type(cfg) ~= "table" or type(cfg.id) ~= "string" then', block, path)


if __name__ == "__main__":
    unittest.main()
