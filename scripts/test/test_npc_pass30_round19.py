"""NPC pass 30 round 19: DeepWell.buildPortal guards portal prompt creation, naming and config inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass30Round19(unittest.TestCase):
    def test_round19_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function buildPortal(): Model'):code.index('local function buildGirl')]
                flat = " ".join(block.split())
                self.assertIn('local okPromptMake = pcall(function() prompt = Instance.new("ProximityPrompt") prompt.Name = "Summon" prompt.ActionText = "Summon" prompt.ObjectText = "DEEP WELL" prompt.HoldDuration = 0 prompt.MaxActivationDistance = 14 prompt.RequiresLineOfSight = false end)', flat, path)
                self.assertIn('if not okPromptMake then prompt = nil end', flat, path)
                self.assertIn('prompt = Instance.new("ProximityPrompt")', block, path)
                self.assertIn('prompt.ActionText = "Summon"', block, path)


if __name__ == "__main__":
    unittest.main()
