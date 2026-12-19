"""World pass 15 round 8: RusticLook.flicker sanitizes stored phase values.

Fresh fault: flicker stored raw base, speed and phase, so a non-number or non-finite value errored the flicker heartbeat arithmetic every third frame."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/RusticLook.luau'
M = ROOT / 'projects/hidden-gems/Server/RusticLook.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function flicker(p, light, base, speed, phase)'):s.index('local flickerStarted = false')]
            self.assertIn('if type(base) ~= "number" or base ~= base or math.abs(base) == math.huge then\n\t\tbase = 1\n\tend', block, str(p))
            self.assertIn('if type(speed) ~= "number" or speed ~= speed or math.abs(speed) == math.huge then\n\t\tspeed = 2.5\n\tend', block, str(p))
            self.assertIn('if type(phase) ~= "number" or phase ~= phase or math.abs(phase) == math.huge then\n\t\tphase = 0\n\tend', block, str(p))
            self.assertLess(block.index('math.abs(base) == math.huge'), block.index('lights[#lights + 1]'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
