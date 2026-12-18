"""NPC pass 29 round 15: NpcTalk lastLineFor guards detached fallback inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass29Round15(unittest.TestCase):
    def test_round15_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                block = code[code.index('local function lastLineFor(model)'):code.index('local started = false')]
                flat = " ".join(block.split())
                self.assertIn('local okFallback, fallback = pcall(function() local fresh = Instance.new("StringValue") fresh.Name = "HG_LastLine" fresh.Value = "" return fresh end)', flat, path)
                self.assertIn('if okFallback then said = fallback else said = nil end', flat, path)

if __name__ == "__main__":
    unittest.main()
