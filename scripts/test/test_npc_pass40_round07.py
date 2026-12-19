"""NPC pass 40 round 07: NpcTalk.nameFor guards the label cleanup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass40Round07(unittest.TestCase):
    def test_round07_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function nameFor'):code.index('local function lastLineFor')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() label = string.gsub(label, "^Girl_", "") label = string.gsub(label, "_", " ") end)', flat, path)
                self.assertIn('label = string.gsub(label, "^Girl_", "")', block, path)
                self.assertIn('label = string.gsub(label, "_", " ")', block, path)


if __name__ == "__main__":
    unittest.main()
