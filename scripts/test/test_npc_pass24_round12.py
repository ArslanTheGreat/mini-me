"""NPC pass 24 round 12: People.place guards the model PivotTo call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass24Round12(unittest.TestCase):
    def test_round12_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function place'):code.index('local function untrack')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() model:PivotTo(CFrame.lookAt(spot, spot + Vector3.new(look.X, 0, look.Z))) end)', flat, path)
                self.assertIn('model:PivotTo(CFrame.lookAt(spot, spot + Vector3.new(look.X, 0, look.Z)))', block, path)


if __name__ == "__main__":
    unittest.main()
