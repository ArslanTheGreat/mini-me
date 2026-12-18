"""FootIK.step clamps a corrupted stored per-leg Weight to 0..1. New in pass 32: pass 29 round 19 sanitized a non-number, NaN or infinite Weight, not a finite value outside 0..1; an out-of-range weight reached control.Weight and the fade compare. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass32Round14Test(unittest.TestCase):
    def test_step_clamps_stored_weight(self) -> None:
        s = code(SRC / "client/FootIK.luau")
        start = s.index("function FootIK.step")
        end = s.index("function FootIK.start", start)
        fn = s[start:end]
        guard = 'weightNow = math.clamp(weightNow, 0, 1); state[leg.name .. "Weight"] = weightNow'
        self.assertIn(guard, fn)
        self.assertLess(fn.index('local weightNow = tonumber(state[leg.name .. "Weight"]) or 0'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("FootIK.planted(weightNow"))

        def clamp(raw):
            return max(0.0, min(1.0, raw))

        self.assertEqual(1.0, clamp(5.0))
        self.assertEqual(0.0, clamp(-3.0))
        self.assertEqual(0.5, clamp(0.5))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/FootIK.luau").read_bytes(),
            (MAP / "Client/FootIK.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
