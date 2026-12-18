"""NPC pass 31 round 04: People build guards HumanoidDescription creation inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round04(unittest.TestCase):
    def test_round04_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local accent = cfg.accent'):code.index('desc.HeadColor = skin')]
                flat = " ".join(block.split())
                self.assertIn('local okDescNew, desc = pcall(function() return Instance.new("HumanoidDescription") end)', flat, path)
                self.assertIn('if not okDescNew or not desc then', flat, path)
                self.assertIn('warn("[People] HumanoidDescription failed for " .. tostring(idText))', flat, path)

if __name__ == "__main__":
    unittest.main()
