"""NPC pass 44 round 16: TownFolk.start guards the look delta math inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass44Round16(unittest.TestCase):
    def test_round16_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('local okLookDelta, lookDX, lookDZ = pcall(function() local lookDX, lookDZ = lookX - x, lookZ - z return lookDX, lookDZ end) if not okLookDelta then lookDX, lookDZ = 0, 0 end', flat, path)
                self.assertIn('local lookDX, lookDZ = lookX - x, lookZ - z', block, path)
                self.assertIn('local okLookDelta, lookDX, lookDZ = pcall(function()', block, path)
                self.assertIn('if not okLookDelta then', block, path)


if __name__ == "__main__":
    unittest.main()
