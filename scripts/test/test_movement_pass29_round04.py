"""MovePose.gaitPhase sanitizes non-number, NaN and infinite phase and distance before the modulo (TEST ONLY). New in pass 29: pass 27 round 20 guarded FootDust stored phase, not MovePose gaitPhase inputs. (TEST ONLY)."""

from __future__ import annotations

import math
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass29Round04Test(unittest.TestCase):
    def test_gait_phase_sanitizes_phase_and_distance(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        start = p.index("function MovePose.gaitPhase")
        end = p.index("function MovePose.footAt", start)
        fn = p[start:end]
        self.assertIn("phase = tonumber(phase) or 0; if phase ~= phase or math.abs(phase) == math.huge then phase = 0 end", fn)
        self.assertIn("distance = tonumber(distance) or 0; if distance ~= distance or math.abs(distance) == math.huge then distance = 0 end", fn)
        self.assertIn("return phase % 1", fn)
        self.assertIn("return (phase + distance / cycle) % 1", fn)

        def gait(phase, distance, cycle):
            phase = phase if isinstance(phase, (int, float)) and phase == phase and abs(phase) != math.inf else 0.0
            distance = distance if isinstance(distance, (int, float)) and distance == distance and abs(distance) != math.inf else 0.0
            if cycle <= 0:
                return phase % 1.0
            return (phase + distance / cycle) % 1.0

        self.assertAlmostEqual((1.0 / 4.08) % 1.0, gait(float("nan"), 1.0, 4.08), places=9)
        self.assertAlmostEqual(0.25, gait(0.25, math.inf, 4.08), places=9)
        self.assertEqual(0.0, gait("bad", "bad", 4.08))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/MovePose.luau").read_bytes(),
            (MAP / "Shared/MovePose.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
