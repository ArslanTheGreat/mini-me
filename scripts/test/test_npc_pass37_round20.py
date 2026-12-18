"""NPC pass 37 round 20: TalkBox.giveWalkBack guards humanoid call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass37Round20(unittest.TestCase):
    def test_round20_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function giveWalkBack'):code.index('function TalkBox.hide')]
                flat = " ".join(block.split())
                self.assertIn('local okHum, hum = pcall(humanoid)', flat, path)
                self.assertIn('if not okHum then hum = nil end', flat, path)


if __name__ == "__main__":
    unittest.main()
