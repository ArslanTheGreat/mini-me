"""MovementClips.choose sanitizes a non-number, NaN, infinite or negative speed before the run compare and playback clamp (TEST ONLY). New in pass 29: pass 28 round 14 scaled huge vectors only, not speed. (TEST ONLY)."""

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


class MovementPass29Round07Test(unittest.TestCase):
    def test_choose_sanitizes_speed(self) -> None:
        c = code(SRC / "shared" / "MovementClips.luau")
        start = c.index("function MovementClips.choose")
        end = c.rindex("return MovementClips")
        fn = c[start:end]
        guard = "speed = tonumber(speed) or 0; if speed ~= speed or math.abs(speed) == math.huge or speed < 0 then speed = 0 end"
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local running = speed >= MovementClips.RunThreshold"))

        def choose_speed(speed, reference=18):
            speed = speed if isinstance(speed, (int, float)) and speed == speed and abs(speed) != math.inf and speed >= 0 else 0.0
            running = speed >= 20
            playback = max(0.6, min(1.6, speed / (26 if running else reference)))
            return ("Run" if running else "Walk"), playback

        self.assertEqual(("Walk", 0.6), choose_speed(float("nan")))
        self.assertEqual(("Walk", 0.6), choose_speed(math.inf))
        self.assertEqual(("Walk", 0.6), choose_speed("bad"))
        self.assertEqual(("Run", 1.0), choose_speed(26.0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/MovementClips.luau").read_bytes(),
            (MAP / "Shared/MovementClips.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
