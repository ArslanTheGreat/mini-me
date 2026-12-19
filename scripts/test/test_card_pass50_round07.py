"""Pass 50 round 07: fast turns and stairs never spin or poison the trail."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass50_pin import ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between, offsets, card_height


class T(unittest.TestCase):
    def test_trail_dt_guard(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        loop = src[src.index("RunService.RenderStepped:Connect(function(dt)"):]
        for token in ("if typeof(dt) ~= \"number\" or dt ~= dt then", "dt = math.clamp(dt, 0, 0.25)", "local now = smoothed[c.slot]", "now = now:Lerp(target, math.clamp(dt * 9, 0, 1))", "now = finiteCFrame(now, target)"):
            self.assertIn(token, loop, token)


if __name__ == "__main__":
    unittest.main(verbosity=2)
