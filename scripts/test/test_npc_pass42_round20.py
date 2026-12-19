"""NPC pass 40 round 20: DeepWell.buildPortal guards the portal prompt fallback clear inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass42Round20(unittest.TestCase):
    def test_round20_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function buildPortal'):code.index('local function buildGirl')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() promptOuter = nil end)', flat, path)
                self.assertIn('promptOuter = nil', block, path)
                self.assertIn('if not okPrompt then', block, path)


if __name__ == "__main__":
    unittest.main()
