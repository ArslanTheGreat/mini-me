"""NPC pass 27 round 20: DeepWell.start guards the PlayerAdded and PlayerRemoving connections inside pcall (pass 52 refreshed: load and save are pcall guarded inside)
"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass27Round20(unittest.TestCase):
    def test_round20_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('local okPlayerAdded = pcall(function() Players.PlayerAdded:Connect(function(player) pcall(load, player)', flat, path)
                self.assertIn('local okPlayerRemoving = pcall(function() Players.PlayerRemoving:Connect(function(player) pcall(function() saveProfile(player) end)', flat, path)
                self.assertIn('Players.PlayerAdded:Connect(function(player)', block, path)
                self.assertIn('Players.PlayerRemoving:Connect(function(player)', block, path)
                self.assertIn('nextPullAt[player] = nil', block, path)


if __name__ == "__main__":
    unittest.main()
