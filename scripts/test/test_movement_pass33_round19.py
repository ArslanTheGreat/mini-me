"""Parkour.step reads input.speed only from a number or string before tonumber. New in pass 33: pass 31 round 07-12 did not guard input.speed, so a table or boolean errored. (TEST ONLY)."""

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


class MovementPass33Round19Test(unittest.TestCase):
    def test_step_guards_input_speed_type(self) -> None:
        p = code(SRC / "shared/Parkour.luau")
        start = p.index("function Parkour.step")
        end = p.index("return Parkour", start)
        fn = p[start:end]
        needle = "local rawInput = input.speed; local rawSpeed = if type(rawInput) == \"number\" or type(rawInput) == \"string\" then tonumber(rawInput) or base else base; if rawSpeed ~= rawSpeed or math.abs(rawSpeed) == math.huge then rawSpeed = base end"
        self.assertIn(needle, fn)
        self.assertNotIn("local rawSpeed = tonumber(input.speed) or base", fn)

        def speed(raw, base):
            s = raw if not isinstance(raw, bool) and isinstance(raw, (int, float, str)) else base
            if isinstance(s, str):
                try:
                    s = float(s)
                except ValueError:
                    s = base
            if s != s or abs(s) == math.inf:
                s = base
            return s

        self.assertEqual(18, speed({}, 18))
        self.assertEqual(18, speed(True, 18))
        self.assertEqual(18, speed("bad", 18))
        self.assertEqual(22.0, speed("22", 18))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Parkour.luau").read_bytes(), (MAP / "Shared/Parkour.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
