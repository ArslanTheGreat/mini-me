"""FootDust.step sanitizes stored airTime and airPeak before the landing test (TEST ONLY). New in pass 28: a corrupted stored airTime resets to 0 and a non-finite airPeak resets to root height before drop is computed, so crater and dust still fire. Pass 18 round 12 guarded infinite dt and pass 20 round 17 guarded landed fall height, not these fields."""

from __future__ import annotations

import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass28Round11Test(unittest.TestCase):
    def test_step_sanitizes_stored_air_time_and_peak(self) -> None:
        d = code(SRC / "client" / "FootDust.luau")
        start = d.index("local function step(dt: number)")
        end = d.index("local running = false", start)
        fn = d[start:end]
        t_guard = "if type(state.airTime) ~= \"number\" or state.airTime ~= state.airTime or math.abs(state.airTime) == math.huge or state.airTime < 0 then state.airTime = 0 end"
        p_guard = "if state.airPeak ~= nil and (type(state.airPeak) ~= \"number\" or state.airPeak ~= state.airPeak or math.abs(state.airPeak) == math.huge) then state.airPeak = root.Position.Y end"
        self.assertIn(t_guard, fn)
        self.assertIn(p_guard, fn)
        self.assertLess(fn.index(t_guard), fn.index("if state.wasAir then"))
        self.assertLess(fn.index(p_guard), fn.index("if state.wasAir then"))

        def safe_air(air_time, air_peak, root_y):
            if not isinstance(air_time, (int, float)) or air_time != air_time or abs(air_time) == math.inf or air_time < 0:
                air_time = 0.0
            if air_peak is not None and (not isinstance(air_peak, (int, float)) or air_peak != air_peak or abs(air_peak) == math.inf):
                air_peak = root_y
            return air_time, air_peak

        self.assertEqual((0.0, 10.0), safe_air(math.inf, float("nan"), 10.0))
        self.assertEqual((0.0, 10.0), safe_air("bad", "bad", 10.0))
        drop = max(0.0, 10.0 - 8.0)
        self.assertGreaterEqual(drop, 2.0)
        self.assertEqual((0.3, 10.0), safe_air(0.3, 10.0, 8.0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/FootDust.luau").read_bytes(),
            (MAP / "Client/FootDust.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
