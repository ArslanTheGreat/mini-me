"""NPC pass 44 round 12: People walker guards the waypoint index advance inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass44Round12(unittest.TestCase):
    def test_round12_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('RunService.Heartbeat:Connect'):code.index('People.tracked = tracked')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() entry.index = entry.index % #entry.waypoints + 1 end)', flat, path)
                self.assertIn('entry.index = entry.index % #entry.waypoints + 1', block, path)
                self.assertIn('entry.rest = 0.35', block, path)


if __name__ == "__main__":
    unittest.main()
