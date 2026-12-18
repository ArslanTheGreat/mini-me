"""NPC pass 30 round 15: DeepWell start guards buildPortal call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass30Round15(unittest.TestCase):
    def test_round15_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('DeepWell.onReady = function'):code.index('local okPrompt, prompt = pcall')]
                flat = " ".join(block.split())
                self.assertIn('local okPortal, builtPortal = pcall(buildPortal)', flat, path)
                self.assertIn('local portal = if okPortal then builtPortal else nil', flat, path)

if __name__ == "__main__":
    unittest.main()
