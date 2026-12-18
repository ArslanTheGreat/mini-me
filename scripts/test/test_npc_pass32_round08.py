"""NPC pass 32 round 08: DeepWell part helper guards property writes and parent inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass32Round08(unittest.TestCase):
    def test_round08_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function part('):code.index('local function buildPortal')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() p.Name = name p.Size = size p.CFrame = cf p.Color = color p.Material = material p.Anchored = true p.TopSurface = Enum.SurfaceType.Smooth p.BottomSurface = Enum.SurfaceType.Smooth if extra then for k, v in pairs(extra) do (p :: any)[k] = v end end p.Parent = parent end)', flat, path)

if __name__ == "__main__":
    unittest.main()
