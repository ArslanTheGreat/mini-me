"""NPC pass 25 round 03: TalkBox.panelOpen guards the snipe frame Visible read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass25Round03(unittest.TestCase):
    def test_round03_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function panelOpen'):code.index('local function bindRemote')]
                flat = " ".join(block.split())
                self.assertIn('local okVisible, visible = pcall(function() if okFrame and isFrame and frame.Visible and tallEnough(frame) then return true end return false end)', flat, path)
                self.assertIn('if okVisible and visible then return true end', flat, path)
                self.assertIn('if okFrame and isFrame and frame.Visible and tallEnough(frame) then', block, path)


if __name__ == "__main__":
    unittest.main()
