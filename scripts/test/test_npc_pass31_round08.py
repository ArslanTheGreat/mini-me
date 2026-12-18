"""NPC pass 31 round 08: People build guards face lookup string.lower call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round08(unittest.TestCase):
    def test_round08_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local areaFace ='):code.index('local accent = cfg.accent')]
                flat = " ".join(block.split())
                self.assertIn('local okAsked, asked = pcall(function()', flat, path)
                self.assertIn('return string.lower(trimmed(cfg.face) or "")', flat, path)
                self.assertIn('if not okAsked or type(asked) ~= "string" then', flat, path)

if __name__ == "__main__":
    unittest.main()
