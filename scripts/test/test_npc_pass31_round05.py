"""NPC pass 31 round 05: People build guards desc colour writes inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round05(unittest.TestCase):
    def test_round05_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local accent = cfg.accent'):code.index('if clothingId(cfg.shirtId) then')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() desc.HeadColor = skin desc.TorsoColor = shirt desc.LeftArmColor = shirt desc.RightArmColor = shirt desc.LeftLegColor = trousers desc.RightLegColor = trousers end)', flat, path)

if __name__ == "__main__":
    unittest.main()
