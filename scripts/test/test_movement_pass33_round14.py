"""MovePose.roundProof treats a non-number or non-string value as 0 before tonumber. New in pass 33: pass 31 round 02 guarded scale and pass 32 round 01 guarded alpha dt, not a table or boolean value operand passed to tonumber. (TEST ONLY)."""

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


class MovementPass33Round14Test(unittest.TestCase):
    def test_round_proof_guards_value_type(self) -> None:
        p = code(SRC / "shared/MovePose.luau")
        start = p.index("function MovePose.roundProof")
        end = p.index("return MovePose", start)
        fn = p[start:end]
        guard = 'if type(value) ~= "number" and type(value) ~= "string" then value = 0 end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local scaled = (tonumber(value) or 0) * factor"))

        def round_proof(value, scale=10):
            if not isinstance(scale, (int, float)) or isinstance(scale, bool) or scale != scale or abs(scale) == math.inf or scale <= 0:
                scale = 10
            if not isinstance(value, (int, float, str)) or isinstance(value, bool):
                value = 0
            try:
                v = float(value)
            except (TypeError, ValueError):
                v = 0.0
            factor = scale
            scaled = v * factor
            if scaled != scaled or abs(scaled) == math.inf:
                scaled = 0
            if scaled < 0:
                return -math.floor(-scaled + 0.5) / factor
            return math.floor(scaled + 0.5) / factor

        self.assertEqual(0, round_proof({}))
        self.assertEqual(0, round_proof(True))
        self.assertEqual(0, round_proof("bad"))
        self.assertEqual(1.2, round_proof("1.23"))
        self.assertEqual(45.1, round_proof(45.05))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/MovePose.luau").read_bytes(), (MAP / "Shared/MovePose.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
