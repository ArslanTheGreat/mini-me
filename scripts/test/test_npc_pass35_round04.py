"""NPC pass 35 round 04: DeepWell.start guards load failed warn inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass35Round04(unittest.TestCase):
    def test_round04_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function load(player: Player)'):code.index('local p = blank()')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() warn("[DeepWell] load failed for " .. tostring(if okName then playerName else "?") .. "; saving is off for this session") end)', flat, path)

if __name__ == "__main__":
    unittest.main()
