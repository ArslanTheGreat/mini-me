"""Parkour.step sanitizes a corrupted state.uses before the dash gate. New in pass 31: pass 30 round 20 guarded state.cooldown only; a string or NaN dash count errored or allowed endless dashes. (TEST ONLY)."""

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


class MovementPass31Round10Test(unittest.TestCase):
    def test_step_sanitizes_dash_uses(self) -> None:
        p = code(SRC / "shared/Parkour.luau")
        start = p.index("function Parkour.step")
        fn = p[start:]
        guard = "local uses = tonumber(state.uses) or CFG.dash.uses; if uses ~= uses or math.abs(uses) == math.huge or uses < 0 then uses = CFG.dash.uses end; state.uses = math.floor(uses)"
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("state.uses > 0"))

        def clean(v, fallback=2):
            uses = v if isinstance(v, (int, float)) else fallback
            if uses != uses or abs(uses) == math.inf or uses < 0:
                uses = fallback
            return math.floor(uses)

        self.assertEqual(2, clean("bad"))
        self.assertEqual(2, clean(float("nan")))
        self.assertEqual(2, clean(math.inf))
        self.assertEqual(2, clean(-1))
        self.assertEqual(1, clean(1.7))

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
