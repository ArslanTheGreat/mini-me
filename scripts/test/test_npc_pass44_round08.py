"""NPC pass 44 round 08: NpcTalk.start guards the cast baked prompt adoption inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass44Round08(unittest.TestCase):
    def test_round08_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function NpcTalk.start()'):code.index('NpcTalk.dressed = dressed')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() prompt = castPrompt end)', flat, path)
                self.assertIn('prompt = castPrompt', block, path)
                self.assertIn('if okCastIs and isCastPrompt then', block, path)


if __name__ == "__main__":
    unittest.main()
