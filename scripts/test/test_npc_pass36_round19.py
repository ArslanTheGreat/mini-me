"""NPC pass 36 round 19: TalkBox startup guards bindRemote call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass36Round19(unittest.TestCase):
    def test_round19_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local okWait = pcall'):code.index('player:SetAttribute("HG_TalkAt"')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() bindRemote(remote) end)', flat, path)


if __name__ == "__main__":
    unittest.main()
