"""NPC pass 27 round 05: TalkBox.build guards the line row and text size limit creation and attachment inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass27Round05(unittest.TestCase):
    def test_round05_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function build()'):code.index('local function place()')]
                flat = " ".join(block.split())
                self.assertIn('local okRow = pcall(function() local row = Instance.new("TextLabel") row.Name = "Line" .. index', flat, path)
                self.assertIn('limit.MaxTextSize = TEXT limit.Parent = row rows[index] = row end', flat, path)
                self.assertIn('if not okRow then rows[index] = nil end', flat, path)
                self.assertIn('row.Name = "Line" .. index', block, path)
                self.assertIn('limit.Parent = row', block, path)
                self.assertIn('rows[index] = row', block, path)


if __name__ == "__main__":
    unittest.main()
