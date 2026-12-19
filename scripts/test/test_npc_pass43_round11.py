"""NPC pass 40 round 11: People walker guards the pause countdown inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass43Round11(unittest.TestCase):
    def test_round11_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('RunService.Heartbeat:Connect'):code.index('People.tracked = tracked')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() entry.pause = entry.pause - dt end)', flat, path)
                self.assertIn('entry.pause = entry.pause - dt', block, path)
                self.assertIn('if (entry.pause or 0) > 0 then', block, path)


if __name__ == "__main__":
    unittest.main()
