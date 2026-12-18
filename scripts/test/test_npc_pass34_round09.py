"""NPC pass 34 round 09: NpcTalk trigger guards lastLineFor call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass34Round09(unittest.TestCase):
    def test_round09_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('prompt.Triggered:Connect(function(player)'):code.index('remote:FireClient(player, displayName, lines)')]
                flat = " ".join(block.split())
                self.assertIn('local okSaid, said = pcall(function() local said = lastLineFor(model) return said end)', flat, path)
                self.assertIn('if not okSaid then said = nil end', flat, path)
                self.assertIn('local said = lastLineFor(model)', flat, path)

if __name__ == "__main__":
    unittest.main()
