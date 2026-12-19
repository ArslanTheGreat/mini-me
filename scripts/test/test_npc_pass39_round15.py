"""NPC pass 38 round 15: People.nearWalker guards the other walker Name checks inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round15(unittest.TestCase):
    def test_round15_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function nearWalker'):code.index('RunService.Heartbeat:Connect')]
                flat = " ".join(block.split())
                self.assertIn('local okAhead, ahead = pcall(function() local ahead = other.model.Name < entry.model.Name if other.model.Name == entry.model.Name then ahead = (other.seq or 0) < (entry.seq or 0) end return ahead end)', flat, path)
                self.assertIn('if not okAhead then ahead = false end', flat, path)
                self.assertIn('local ahead = other.model.Name < entry.model.Name', block, path)
                self.assertIn('ahead = (other.seq or 0) < (entry.seq or 0)', block, path)
                self.assertIn('if not okAhead then', block, path)


if __name__ == "__main__":
    unittest.main()
