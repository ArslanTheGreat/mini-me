"""NPC pass 36 round 04: DeepWell load guards collection scan inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass36Round04(unittest.TestCase):
    def test_round04_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.start'):code.rindex('return DeepWell')]
                flat = " ".join(block.split())
                self.assertIn('local cleanCollection = {} pcall(function() if type(data.collection) == "table" then for _, girl in ipairs(DeepWell.GIRLS) do', flat, path)


if __name__ == "__main__":
    unittest.main()
