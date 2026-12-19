"""NPC pass 40 round 20: DeepWell.load guards the unsafe clear inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass41Round20(unittest.TestCase):
    def test_round20_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function load(player: Player)'):code.index('for _, player in ipairs(Players:GetPlayers())')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() unsafe[player] = nil end)', flat, path)
                self.assertIn('unsafe[player] = nil', block, path)
                self.assertIn('if not ok or (data ~= nil and type(data) ~= "table") then', block, path)


if __name__ == "__main__":
    unittest.main()
