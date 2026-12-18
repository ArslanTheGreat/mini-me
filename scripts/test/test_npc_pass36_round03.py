"""NPC pass 36 round 03: DeepWell.pulse guards bumpLight calls inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass36Round03(unittest.TestCase):
    def test_round03_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.pulse'):code.index('function DeepWell.cheer')]
                flat = " ".join(block.split())
                self.assertIn('pcall(bumpLight, face, 2.5)', flat, path)
                self.assertIn('pcall(bumpLight, beam, 1.4)', flat, path)


if __name__ == "__main__":
    unittest.main()
