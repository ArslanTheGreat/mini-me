"""NPC pass 33 round 05: NpcTalk.lastLineFor guards the fallback last-line creation, name and value inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass33Round05(unittest.TestCase):
    def test_round05_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function lastLineFor'):code.index('local started = false')]
                flat = " ".join(block.split())
                self.assertIn('local okFallback, fallback = pcall(function() said = Instance.new("StringValue") said.Name = "HG_LastLine" said.Value = "" return said end)', flat, path)
                self.assertIn('if not okFallback then said = nil else said = fallback end', flat, path)
                self.assertIn('said = Instance.new("StringValue")', block, path)
                self.assertIn('said.Name = "HG_LastLine"', block, path)


if __name__ == "__main__":
    unittest.main()
