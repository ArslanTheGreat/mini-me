"""NPC pass 40 round 04: TalkBox.say guards the seen line and shown insert inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass41Round04(unittest.TestCase):
    def test_round04_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TalkBox.say'):code.index('local function tallEnough')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() seenLine[line] = true shown[#shown + 1] = line end)', flat, path)
                self.assertIn('seenLine[line] = true', block, path)
                self.assertIn('shown[#shown + 1] = line', block, path)
                self.assertIn('if line ~= "" and not seenLine[line] then', block, path)


if __name__ == "__main__":
    unittest.main()
