"""NPC pass 30 round 16: DeepWell control State guards DeepWell.state read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass30Round16(unittest.TestCase):
    def test_round16_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('if action == "State" then'):code.index('return "unknown"')]
                flat = " ".join(block.split())
                self.assertIn('local okState, state = pcall(function() local snapshot = DeepWell.state(who) return snapshot.dust end)', flat, path)
                self.assertIn('return tostring(if okState and state ~= nil then state else "0")', flat, path)

if __name__ == "__main__":
    unittest.main()
