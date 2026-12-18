"""Parkour.step sanitizes a corrupted state.energy before the boost block. New in pass 31: pass 30 round 20 guarded state.cooldown only; a string or NaN energy errored or poisoned the boost drain and refill. (TEST ONLY)."""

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


class MovementPass31Round08Test(unittest.TestCase):
    def test_step_sanitizes_energy(self) -> None:
        p = code(SRC / "shared/Parkour.luau")
        start = p.index("function Parkour.step")
        fn = p[start:]
        guard = "local energy = tonumber(state.energy) or 1; if energy ~= energy or math.abs(energy) == math.huge or energy < 0 then energy = 1 end; state.energy = math.clamp(energy, 0, 1)"
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if state.boosting then"))

        def clean(v):
            energy = v if isinstance(v, (int, float)) else 1
            if energy != energy or abs(energy) == math.inf or energy < 0:
                energy = 1
            return max(0.0, min(1.0, energy))

        self.assertEqual(1.0, clean("bad"))
        self.assertEqual(1.0, clean(float("nan")))
        self.assertEqual(1.0, clean(math.inf))
        self.assertEqual(1.0, clean(2.0))
        self.assertEqual(0.5, clean(0.5))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/Parkour.luau").read_bytes(),
            (MAP / "Shared/Parkour.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
