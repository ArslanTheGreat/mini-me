"""Movement audit pass 26 round 13: Parkour.step rejects non-finite input speed (TEST ONLY).

New in pass 26: the parkour step now sanitizes a non-number, NaN or infinite input speed back
to the base speed before the clamp, so a bad speed cannot make every plan speed NaN or stick.
Pass 24 round 15 sanitized burstSpeed in PlayerMoves; Parkour.step input.speed had no guard.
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


class MovementPass26Round13Test(unittest.TestCase):
    def test_step_rejects_nonfinite_input_speed(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        start = p.index("local base = if input.sprint")
        end = p.index("if not Parkour.anyOn() then", start)
        fn = p[start:end]
        guard = 'local rawInput = input.speed; local rawSpeed = if type(rawInput) == "number" or type(rawInput) == "string" then tonumber(rawInput) or base else base; if rawSpeed ~= rawSpeed or math.abs(rawSpeed) == math.huge then rawSpeed = base end'
        self.assertIn(guard, fn)
        self.assertIn("local inSpeed = math.max(rawSpeed, CFG.walk)", fn)
        self.assertLess(fn.index(guard), fn.index("local inSpeed"))

        def in_speed(speed, base=18):
            raw = speed if isinstance(speed, (int, float)) else base
            if raw != raw or abs(raw) == math.inf:
                raw = base
            return max(raw, 18)

        self.assertEqual(18, in_speed(float("nan"), 18))
        self.assertEqual(26, in_speed(math.inf, 26))
        self.assertEqual(26, in_speed(26, 18))
        self.assertEqual(18, in_speed("bad", 18))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared" / "Parkour.luau").read_bytes(),
            (MAP / "Shared" / "Parkour.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
