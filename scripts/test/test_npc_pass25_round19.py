"""NPC pass 25 round 19: DeepWell.start guards the DeepWellControl lookup and old control destroy inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass25Round19(unittest.TestCase):
    def test_round19_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.start()'):code.index('control.OnInvoke = function')]
                flat = " ".join(block.split())
                self.assertIn('local okFindControl, control = pcall(function() local control = game:GetService("ServerStorage"):FindFirstChild("DeepWellControl") return control end)', flat, path)
                self.assertIn('if not okFindControl then control = nil end', flat, path)
                self.assertIn('pcall(function() control:Destroy() end)', flat, path)
                self.assertIn('local control = game:GetService("ServerStorage"):FindFirstChild("DeepWellControl")', block, path)
                self.assertIn('control = Instance.new("BindableFunction")', block, path)


if __name__ == "__main__":
    unittest.main()
