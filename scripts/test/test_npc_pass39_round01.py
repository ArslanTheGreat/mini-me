"""NPC pass 38 round 01: TalkBox.viewport guards the fallback viewport size build inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round01(unittest.TestCase):
    def test_round01_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function viewport()'):code.index('local function tooLong')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() size = Vector2.new(1280, 720) end)', flat, path)
                self.assertIn('if not okSize or size == nil then', flat, path)
                self.assertIn('size = Vector2.new(1280, 720)', block, path)


if __name__ == "__main__":
    unittest.main()
