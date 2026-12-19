"""Parkour.step sanitizes every cooldown value before the decrement loop. New in pass 32: pass 30 round 20 rebuilt a missing or non-table cooldown table and pass 31 guarded energy, t, uses and mode, not the per-key cooldown values; a string errored and a NaN stayed non-finite. (TEST ONLY)."""

from __future__ import annotations

import math
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"
KEYS = ("dash", "roll", "vault", "wallrun", "slide")


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass32Round11Test(unittest.TestCase):
    def test_step_sanitizes_cooldown_values(self) -> None:
        p = code(SRC / "shared/Parkour.luau")
        start = p.index("function Parkour.step")
        end = p.index("return Parkour", start)
        fn = p[start:end]
        needle = "local cd = tonumber(state.cooldown[key]) or 0; if cd ~= cd or math.abs(cd) == math.huge or cd < 0 then cd = 0 end; state.cooldown[key] = math.max(0, cd - dt)"
        self.assertIn(needle, fn)

        def clean(raw, dt=0.1):
            cd = raw if isinstance(raw, (int, float)) and raw == raw and abs(raw) != math.inf and raw >= 0 else 0
            return max(0.0, cd - dt)

        self.assertEqual(0.0, clean("bad"))
        self.assertEqual(0.0, clean(float("nan")))
        self.assertEqual(0.0, clean(-2))
        self.assertAlmostEqual(0.4, clean(0.5), places=9)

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
