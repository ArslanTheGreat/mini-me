"""RusticLook.flickerStart skips invalid light entries.

Fresh fault: the flicker heartbeat wrote l.light.Brightness for every stored entry, so a malformed or destroyed light entry errored the whole flicker pass.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/RusticLook.luau'
M = ROOT / 'projects/hidden-gems/Server/RusticLook.luau'


class T(unittest.TestCase):
    def test_flicker_skips_invalid_entries(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function Look.flickerStart()'):s.index('local function lanternAt(')]
            # World pass 17 round 8: l.light must be an Instance before the heartbeat reads .Parent.
            self.assertIn('\t\t\tif type(l) ~= "table" or typeof(l.light) ~= "Instance" or not l.light.Parent then\n\t\t\t\tcontinue\n\t\t\tend\n\t\t\tl.light.Brightness = l.base * (0.86 + 0.14 * math.sin(t * l.speed + l.phase))', block, str(p))
            self.assertLess(block.index('if type(l) ~= "table" or typeof(l.light) ~= "Instance" or not l.light.Parent then'), block.index('l.light.Brightness ='), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
