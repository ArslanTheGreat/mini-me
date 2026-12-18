"""NPC pass 26 round 12: People heartbeat guards the player HumanoidRootPart lookup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass26Round12(unittest.TestCase):
    def test_round12_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local nearest, best = nil, 1e9'):code.index('if entry.humanoid and entry.waypoints')]
                flat = " ".join(block.split())
                self.assertIn('local okHrp, hrp = pcall(function() local hrp = ch and ch:FindFirstChild("HumanoidRootPart") return hrp end)', flat, path)
                self.assertIn('if not okHrp then hrp = nil end', flat, path)
                self.assertIn('local hrp = ch and ch:FindFirstChild("HumanoidRootPart")', block, path)
                self.assertIn('if ch ~= nil and typeof(ch) ~= "Instance" then', block, path)


if __name__ == "__main__":
    unittest.main()
