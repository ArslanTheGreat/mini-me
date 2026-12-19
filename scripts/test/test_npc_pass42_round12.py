"""NPC pass 40 round 12: People.turnBody guards the nearest door look target inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass42Round12(unittest.TestCase):
    def test_round12_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function turnBody'):code.index('local function nearWalker')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() target = CFrame.lookAt(here, Vector3.new(nearest.X, here.Y, nearest.Z)) end)', flat, path)
                self.assertIn('target = CFrame.lookAt(here, Vector3.new(nearest.X, here.Y, nearest.Z))', block, path)
                self.assertIn('if finite(dx) and finite(dz) and dx * dx + dz * dz > 0.04 then', block, path)


if __name__ == "__main__":
    unittest.main()
