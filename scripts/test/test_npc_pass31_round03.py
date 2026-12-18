"""NPC pass 31 round 03: NpcTalk start guards wiredPrompts write and disconnects on failure"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round03(unittest.TestCase):
    def test_round03_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('if not wiredPrompts[prompt] then'):code.index('dressed += 1')]
                flat = " ".join(block.split())
                self.assertIn('local okWire = pcall(function() wiredPrompts[prompt] = true end)', flat, path)
                self.assertIn('if not okWire then', flat, path)
                self.assertIn('pcall(function() if connection then connection:Disconnect() end end)', flat, path)
                self.assertIn('wiredPrompts[prompt] = true', block, path)

if __name__ == "__main__":
    unittest.main()
