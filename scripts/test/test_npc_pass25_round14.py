"""NPC pass 25 round 14: TownFolk.clearAt guards the TownFolk folder lookup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass25Round14(unittest.TestCase):
    def test_round14_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function clearAt'):code.index('local doors:')]
                flat = " ".join(block.split())
                self.assertIn('local okFolkFolder, folkFolder = pcall(function() local folkFolder = workspace:FindFirstChild("TownFolk") return folkFolder end)', flat, path)
                self.assertIn('if not okFolkFolder then folkFolder = nil end', flat, path)
                self.assertIn('local folkFolder = workspace:FindFirstChild("TownFolk")', block, path)
                self.assertIn('params.FilterDescendantsInstances = if folkFolder then { folkFolder } else {}', block, path)


if __name__ == "__main__":
    unittest.main()
