"""NPC pass 28 round 12: NpcTalk start prunes stale wiredClicks detectors inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass28Round12(unittest.TestCase):
    def test_round12_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('for detector in pairs(wiredClicks) do', code, path)
                block = code[code.index('for detector in pairs(wiredClicks) do'):]
                flat = " ".join(block.split())
                self.assertIn('local okClickGone, clickGone = pcall(function() if not detector or not detector.Parent then return true end return false end)', flat, path)
                self.assertIn('if okClickGone and clickGone then wiredClicks[detector] = nil end', flat, path)

if __name__ == "__main__":
    unittest.main()
