"""NPC pass 27 round 08: NpcTalk.start guards the model child list scan inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass27Round08(unittest.TestCase):
    def test_round08_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('local okChildren = pcall(function() for _, child in ipairs(model:GetChildren()) do table.insert(children, child) end end)', flat, path)
                self.assertIn('for _, child in ipairs(model:GetChildren()) do', block, path)
                self.assertIn('table.insert(children, child)', block, path)


if __name__ == "__main__":
    unittest.main()
