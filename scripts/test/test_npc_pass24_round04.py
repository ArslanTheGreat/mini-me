"""NPC pass 24 round 04: TalkBox.panelOpen guards the SnipeHud and panel FindFirstChild lookups inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass24Round04(unittest.TestCase):
    def test_round04_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function panelOpen'):code.index('local function bindRemote')]
                flat = " ".join(block.split())
                self.assertIn('local okSnipe, snipe = pcall(function() local snipe = playerGui:FindFirstChild("SnipeHud") return snipe end)', flat, path)
                self.assertIn('if not okSnipe then snipe = nil end', flat, path)
                self.assertIn('local okGuiFind, gui = pcall(function() local gui = playerGui:FindFirstChild(name) return gui end)', flat, path)
                self.assertIn('if not okGuiFind then gui = nil end', flat, path)
                self.assertIn('local snipe = playerGui:FindFirstChild("SnipeHud")', block, path)
                self.assertIn('local gui = playerGui:FindFirstChild(name)', block, path)


if __name__ == "__main__":
    unittest.main()
