"""NPC pass 29 round 14: NpcTalk nameFor guards raw model Name compare inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass29Round14(unittest.TestCase):
    def test_round14_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                block = code[code.index('local function nameFor(model)'):code.index('local function lastLineFor(model)')]
                flat = " ".join(block.split())
                self.assertIn('local okRawName, rawModelName = pcall(function() return model.Name end)', flat, path)
                self.assertIn('if shown ~= "" and shown ~= "Humanoid" and (not okRawName or shown ~= rawModelName) then', flat, path)

if __name__ == "__main__":
    unittest.main()
