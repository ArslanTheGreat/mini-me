"""NPC pass 26 round 20: DeepWell.start guards creating, naming and attaching the new DeepWellControl inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass26Round20(unittest.TestCase):
    def test_round20_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.start()'):code.index('control.OnInvoke = function')]
                flat = " ".join(block.split())
                self.assertIn('local okMakeControl = pcall(function() control = Instance.new("BindableFunction") control.Name = "DeepWellControl" control.Parent = game:GetService("ServerStorage") end)', flat, path)
                self.assertIn('if not okMakeControl then control = nil end', flat, path)
                self.assertIn('control = Instance.new("BindableFunction")', block, path)
                self.assertIn('control.Parent = game:GetService("ServerStorage")', block, path)


if __name__ == "__main__":
    unittest.main()
