"""NPC pass 28 round 01: People.build guards the R6 rig check inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass28Round01(unittest.TestCase):
    def test_round01_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                block = code[code.index('function People.build'):code.index('local function rigOf')]
                flat = " ".join(block.split())
                self.assertEqual(2, flat.count('local okRigCheck, goodRig = pcall(function() return r6RigOk(model, human) end)'), path)
                self.assertEqual(2, block.count('okR6 = okRigCheck and goodRig == true'), path)

if __name__ == "__main__":
    unittest.main()
