"""NPC pass 36 round 08: TownFolk.start guards loop summary print inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass36Round08(unittest.TestCase):
    def test_round08_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TownFolk.start'):code.index('return TownFolk')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() print(string.format("[Folk] loop %s: %s", cfg.name, table.concat(partsText, " -> "))) end)', flat, path)


if __name__ == "__main__":
    unittest.main()
