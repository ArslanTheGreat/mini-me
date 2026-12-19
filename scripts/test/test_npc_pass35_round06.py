"""NPC pass 35 round 06: TownFolk.start guards final summary print inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass35Round06(unittest.TestCase):
    def test_round06_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TownFolk.start'):code.index('return TownFolk')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() print(string.format("[Folk] %d people built on stock R6, %d Humanoids, %d parts", built, humans, #list)) end)', flat, path)

if __name__ == "__main__":
    unittest.main()
