"""NPC pass 38 round 04: TalkBox.say guards the idle timer clock read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round04(unittest.TestCase):
    def test_round04_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('local okIdle, nowIdle = pcall(function() return os.clock() + IDLE_SECONDS end)', flat, path)
                self.assertIn('if okIdle and type(nowIdle) == "number" then hideAt = nowIdle else hideAt = 0 end', flat, path)
                self.assertIn('return os.clock() + IDLE_SECONDS', block, path)
                self.assertIn('hideAt = nowIdle', block, path)


if __name__ == "__main__":
    unittest.main()
