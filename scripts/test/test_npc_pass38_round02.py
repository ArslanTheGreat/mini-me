"""NPC pass 38 round 02: TalkBox.stopWalk guards the humanoid lookup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round02(unittest.TestCase):
    def test_round02_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function stopWalk()'):code.index('local function giveWalkBack()')]
                flat = " ".join(block.split())
                self.assertIn('local okHum, hum = pcall(humanoid)', flat, path)
                self.assertIn('if not okHum then hum = nil end', flat, path)
                self.assertIn('pcall(humanoid)', block, path)
                self.assertIn('if not hum then', block, path)


if __name__ == "__main__":
    unittest.main()
