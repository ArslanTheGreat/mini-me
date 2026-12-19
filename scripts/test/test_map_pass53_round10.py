"""Map audit pass 53 round 10: The Claim prompt called Claim.claim with no player type guard and no per-player click cooldown. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass53Round10(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Claim.luau').read_text(encoding='utf-8')
            self.assertIn('local promptAt = setmetatable({}, { __mode = "k" })', s, "Claim.luau" + "/" + base.name)
            self.assertIn('if promptAt[player] and now - promptAt[player] < 0.3 then', s, "Claim.luau" + "/" + base.name)
            self.assertIn('promptAt[player] = now', s, "Claim.luau" + "/" + base.name)
            block = s[s.index('claimPrompt.Triggered:Connect'):s.index("collectPrompt.Triggered:Connect", s.index('claimPrompt.Triggered:Connect'))]
            self.assertIn('if promptAt[player] and now - promptAt[player] < 0.3 then', block, "Claim.luau" + "/" + base.name)
        self.assertEqual((BETA / 'Claim.luau').read_text(encoding='utf-8'), (MAP / 'Claim.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
