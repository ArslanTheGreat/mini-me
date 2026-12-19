"""NPC pass 40 round 09: People.rigOf guards the rig joint store inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass41Round09(unittest.TestCase):
    def test_round09_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function rigOf'):code.index('local function place')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() rig[key] = { joint = joint, base = base } end)', flat, path)
                self.assertIn('rig[key] = { joint = joint, base = base }', block, path)
                self.assertIn('if okBase and base ~= nil then', block, path)


if __name__ == "__main__":
    unittest.main()
