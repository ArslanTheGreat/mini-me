"""NPC pass 38 round 18: TalkBox startup guards PlayerGui wait inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round18(unittest.TestCase):
    def test_round18_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local player ='):code.index('local function humanoid')]
                flat = " ".join(block.split())
                self.assertIn('local okPlayerGui = pcall(function() playerGui = player:WaitForChild("PlayerGui") end)', flat, path)
                self.assertIn('if not okPlayerGui then playerGui = nil end', flat, path)


if __name__ == "__main__":
    unittest.main()
