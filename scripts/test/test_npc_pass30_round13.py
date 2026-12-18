"""NPC pass 30 round 13: TownFolk.start guards the blocked-loop fallback findSpot call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass30Round13(unittest.TestCase):
    def test_round13_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TownFolk.start()'):code.index('TownFolk.FOLK = FOLK')]
                flat = " ".join(block.split())
                self.assertIn('local okFallbackSpot, sx, sz = pcall(function() local sx, sz = findSpot(cfg.x, cfg.z, occupied) return sx, sz end)', flat, path)
                self.assertIn('if not okFallbackSpot then sx, sz = nil, nil end', flat, path)
                self.assertIn('local sx, sz = findSpot(cfg.x, cfg.z, occupied)', block, path)


if __name__ == "__main__":
    unittest.main()
