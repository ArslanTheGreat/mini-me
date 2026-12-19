"""NPC pass 28 round 02: People r6RigOk guards the R6 enum lookup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass28Round02(unittest.TestCase):
    def test_round02_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                block = code[code.index('local function r6RigOk'):code.index('function People.build')]
                flat = " ".join(block.split())
                self.assertIn('local okR6Enum, r6Type = pcall(function() return Enum.HumanoidRigType.R6 end)', flat, path)
                self.assertIn('if okRig and rig ~= nil and (not okR6Enum or rig ~= r6Type) then', flat, path)

if __name__ == "__main__":
    unittest.main()
