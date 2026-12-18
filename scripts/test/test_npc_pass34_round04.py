"""NPC pass 34 round 04: DeepWell.pulse guards pulse log print inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass34Round04(unittest.TestCase):
    def test_round04_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.pulse'):code.index('function DeepWell.cheer')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() print("[DeepWell] portal pulses for the pull price") end)', flat, path)

if __name__ == "__main__":
    unittest.main()
