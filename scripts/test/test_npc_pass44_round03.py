"""NPC pass 44 round 03: TalkBox.giveWalkBack guards the restored walk speed store inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass44Round03(unittest.TestCase):
    def test_round03_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function giveWalkBack'):code.index('function TalkBox.hide()')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() walk = speed end)', flat, path)
                self.assertIn('walk = speed', block, path)
                self.assertIn('if okWalk and type(speed) == "number" and speed == speed and math.abs(speed) ~= math.huge then', block, path)


if __name__ == "__main__":
    unittest.main()
