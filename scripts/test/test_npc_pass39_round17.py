"""NPC pass 38 round 17: DeepWell.beginPaidPull guards the clock read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round17(unittest.TestCase):
    def test_round17_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function beginPaidPull'):code.index('local function endPaidPull')]
                flat = " ".join(block.split())
                self.assertIn('local okNow, now = pcall(function() return os.clock() end)', flat, path)
                self.assertIn('if not okNow or type(now) ~= "number" or now ~= now or math.abs(now) == math.huge then now = 0 end', flat, path)
                self.assertIn('return os.clock()', block, path)
                self.assertIn('if now < readyAt then', block, path)


if __name__ == "__main__":
    unittest.main()
