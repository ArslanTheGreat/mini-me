"""NPC pass 24 round 15: TownFolk.start guards the People.stand call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass24Round15(unittest.TestCase):
    def test_round15_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TownFolk.start'):code.index('TownFolk.FOLK = FOLK')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() People.stand(model, look) end)', flat, path)
                self.assertIn('People.stand(model, look)', block, path)


if __name__ == "__main__":
    unittest.main()
