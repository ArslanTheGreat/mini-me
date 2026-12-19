"""NPC pass 34 round 08: NpcTalk trigger guards nameFor call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass34Round08(unittest.TestCase):
    def test_round08_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('prompt.Triggered:Connect(function(player)'):code.index('remote:FireClient(player, displayName, lines)')]
                flat = " ".join(block.split())
                self.assertIn('local okDisplay, displayName = pcall(function() local displayName = nameFor(model) return displayName end)', flat, path)
                self.assertIn('if not okDisplay or type(displayName) ~= "string" or displayName == "" then displayName = NpcTalk.PROMPT end', flat, path)
                self.assertIn('local displayName = nameFor(model)', flat, path)

if __name__ == "__main__":
    unittest.main()
