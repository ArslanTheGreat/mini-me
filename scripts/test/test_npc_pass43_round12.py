"""NPC pass 40 round 12: People walker guards the rest countdown inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass43Round12(unittest.TestCase):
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
                self.assertIn('pcall(function() entry.rest = entry.rest - dt end)', flat, path)
                self.assertIn('entry.rest = entry.rest - dt', block, path)
                self.assertIn('if (entry.rest or 0) > 0 then', block, path)


if __name__ == "__main__":
    unittest.main()
