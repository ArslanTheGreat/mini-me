"""NPC pass 36 round 20: TalkBox startup guards HG_TalkAt attribute write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass36Round20(unittest.TestCase):
    def test_round20_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local okHeartbeat = pcall'):code.index('return TalkBox')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() player:SetAttribute("HG_TalkAt", os.clock()) end)', flat, path)


if __name__ == "__main__":
    unittest.main()
