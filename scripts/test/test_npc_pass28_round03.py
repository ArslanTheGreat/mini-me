"""NPC pass 28 round 03: People.build guards desc:Destroy calls inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass28Round03(unittest.TestCase):
    def test_round03_guard(self) -> None:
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
                self.assertGreaterEqual(flat.count('pcall(function() desc:Destroy() end)'), 3, path)
                self.assertEqual(flat.count('desc:Destroy()'), flat.count('pcall(function() desc:Destroy() end)'), path)

if __name__ == "__main__":
    unittest.main()
