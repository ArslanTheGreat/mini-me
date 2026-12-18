"""NPC pass 37 round 05: TownFolk.start guards no floor prints inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass37Round05(unittest.TestCase):
    def test_round05_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TownFolk.start'):code.index('return TownFolk')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() print(string.format("[Folk] %s skipped: no floor", cfg.name)) end)', flat, path)
                self.assertEqual(flat.count('pcall(function() print(string.format("[Folk] %s skipped: no floor", cfg.name)) end)'), 2, path)


if __name__ == "__main__":
    unittest.main()
