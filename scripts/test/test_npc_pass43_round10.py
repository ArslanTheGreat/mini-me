"""NPC pass 40 round 10: People.turnBody guards the home look target inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass43Round10(unittest.TestCase):
    def test_round10_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function turnBody'):code.index('local function nearWalker')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() target = CFrame.lookAt(here, here + look) end)', flat, path)
                self.assertIn('target = CFrame.lookAt(here, here + look)', block, path)
                self.assertIn('if look and finite(look.X) and finite(look.Z)', block, path)


if __name__ == "__main__":
    unittest.main()
