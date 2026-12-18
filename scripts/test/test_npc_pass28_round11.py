"""NPC pass 28 round 11: NpcTalk start guards lastLineFor call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass28Round11(unittest.TestCase):
    def test_round11_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                block = code[code.index('function NpcTalk.start'):]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() lastLineFor(model) end) pcall(function() attachClick(model) end)', flat, path)

if __name__ == "__main__":
    unittest.main()
