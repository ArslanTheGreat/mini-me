"""NPC pass 38 round 17: DeepWell.rollOnce guards the duplicate refund failed warn inside pcall"""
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
                block = code[code.index('local function rollOnce'):code.index('local function beginPaidPull')]
                flat = " ".join(block.split())
                self.assertIn('if not called or added == false then pcall(function() warn("[DeepWell] duplicate refund failed: " .. tostring(added)) end) end', flat, path)
                self.assertIn('warn("[DeepWell] duplicate refund failed: " .. tostring(added))', block, path)


if __name__ == "__main__":
    unittest.main()
