"""NPC pass 27 round 11: People.faceOn guards SurfaceGui creation, name and attachment inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass27Round11(unittest.TestCase):
    def test_round11_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function faceOn'):code.index('function People.build')]
                flat = " ".join(block.split())
                self.assertIn('local okGui, gui = pcall(function() local gui = Instance.new("SurfaceGui") gui.Name = "Face" gui.Face = Enum.NormalId.Front gui.CanvasSize = Vector2.new(100, 100) gui.Parent = head return gui end)', flat, path)
                self.assertIn('if not okGui or not gui then return end', flat, path)
                self.assertIn('local gui = Instance.new("SurfaceGui")', block, path)
                self.assertIn('gui.Name = "Face"', block, path)
                self.assertIn('gui.Parent = head', block, path)


if __name__ == "__main__":
    unittest.main()
