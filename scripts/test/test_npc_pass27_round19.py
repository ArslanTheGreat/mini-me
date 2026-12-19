"""NPC pass 27 round 19: DeepWell.start guards the portal summon prompt lookup and Triggered connection inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass27Round19(unittest.TestCase):
    def test_round19_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.start()'):code.index('return DeepWell')]
                flat = " ".join(block.split())
                self.assertIn('local okPrompt, prompt = pcall(function() local prompt = portal:FindFirstChild("Portal step") and portal["Portal step"]:FindFirstChild("Summon") return prompt end)', flat, path)
                self.assertIn('pcall(function() (prompt :: ProximityPrompt).Triggered:Connect(function(player) open:FireClient(player, DeepWell.state(player)) end) end)', flat, path)
                self.assertIn('local prompt = portal:FindFirstChild("Portal step") and portal["Portal step"]:FindFirstChild("Summon")', block, path)
                self.assertIn('(prompt :: ProximityPrompt).Triggered:Connect(function(player)', block, path)


if __name__ == "__main__":
    unittest.main()
