"""NPC pass 35 round 03: DeepWell.start guards portal summary print inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass35Round03(unittest.TestCase):
    def test_round03_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.start'):code.rindex('return DeepWell')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() print("[DeepWell] portal at", DeepWell.PORTAL, "girls", #DeepWell.GIRLS) end)', flat, path)

if __name__ == "__main__":
    unittest.main()
