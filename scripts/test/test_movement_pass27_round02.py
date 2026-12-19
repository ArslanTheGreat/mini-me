"""Movement audit pass 27 round 02: MovePose.step sanitizes corrupted beat state (TEST ONLY).

New in pass 27: MovePose.step now normalizes a non-number, NaN or infinite beatLeft, beatSeconds or beat (and negative beatLeft) before the beat math.
"""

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


class MovementPass27Round02Test(unittest.TestCase):
    def test_fix_guard_and_behavior(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        start = p.index("function MovePose.step")
        end = p.index("function MovePose.", start + 10)
        step = p[start:end]
        for guard in [
            'if type(state.beatLeft) ~= "number" or state.beatLeft ~= state.beatLeft or math.abs(state.beatLeft) == math.huge then state.beatLeft = 0 end',
            'if state.beatLeft < 0 then state.beatLeft = 0 end',
            'if type(state.beatSeconds) ~= "number" or state.beatSeconds ~= state.beatSeconds or math.abs(state.beatSeconds) == math.huge or state.beatSeconds <= 0 then state.beatSeconds = MovePose.BEAT.seconds end',
            'if type(state.beat) ~= "number" or state.beat ~= state.beat or math.abs(state.beat) == math.huge then state.beat = 0 end',
        ]:
            self.assertIn(guard, step)
            self.assertLess(step.index(guard), step.index("if state.beatLeft > 0 then"))
        self.assertLess(
            step.index("state.beatSeconds <= 0 then state.beatSeconds = MovePose.BEAT.seconds"),
            step.index("beat = state.beat * (state.beatLeft / state.beatSeconds)"),
        )

        def clean(beat_left, beat_seconds, beat):
            if not isinstance(beat_left, (int, float)) or beat_left != beat_left or abs(beat_left) == math.inf:
                beat_left = 0.0
            if beat_left < 0:
                beat_left = 0.0
            if not isinstance(beat_seconds, (int, float)) or beat_seconds != beat_seconds or abs(beat_seconds) == math.inf or beat_seconds <= 0:
                beat_seconds = 0.25
            if not isinstance(beat, (int, float)) or beat != beat or abs(beat) == math.inf:
                beat = 0.0
            if beat_left <= 0:
                return 0.0
            return beat * (max(0.0, beat_left - 0.1) / beat_seconds)

        for bad in [
            (float("nan"), 0.25, 9), (math.inf, 0.25, 9), ("bad", 0.25, 9),
            (0.2, float("nan"), 9), (0.2, 0, 9), (0.2, 0.25, float("nan")),
        ]:
            self.assertTrue(math.isfinite(clean(*bad)))
        self.assertAlmostEqual(9 * (0.1 / 0.25), clean(0.2, 0.25, 9), places=9)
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
