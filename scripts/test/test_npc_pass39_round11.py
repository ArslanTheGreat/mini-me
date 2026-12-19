"""NPC pass 38 round 11: People.rigOf guards the joint FindFirstChild call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round11(unittest.TestCase):
    def test_round11_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function rigOf'):code.index('local function place')]
                flat = " ".join(block.split())
                self.assertIn('local okFindJoint, joint = pcall(function() return model:FindFirstChild(name, true) end)', flat, path)
                self.assertIn('if not okFindJoint then joint = nil end', flat, path)
                self.assertIn('model:FindFirstChild(name, true)', block, path)
                self.assertIn('for key, name in pairs(JOINT_NAMES) do', block, path)


if __name__ == "__main__":
    unittest.main()
