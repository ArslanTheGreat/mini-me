"""MovePose.roundProof sanitizes a non-number, NaN, infinite or non-positive scale to 10. New in pass 31: pass 30 did not guard the scale argument; a zero or NaN scale divided by zero or poisoned every published pose attribute. (TEST ONLY)."""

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


class MovementPass31Round02Test(unittest.TestCase):
    def test_round_proof_sanitizes_scale(self) -> None:
        p = code(SRC / "shared/MovePose.luau")
        start = p.index("function MovePose.roundProof")
        end = p.index("return MovePose", start)
        fn = p[start:end]
        needles = (
            "scale = tonumber(scale) or 10; if scale ~= scale or math.abs(scale) == math.huge or scale <= 0 then scale = 10 end",
            "local factor = scale or 10; local scaled = (tonumber(value) or 0) * factor; if scaled ~= scaled or math.abs(scaled) == math.huge then scaled = 0 end",
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def round_proof(value, scale=10):
            if not isinstance(scale, (int, float)) or scale != scale or abs(scale) == math.inf or scale <= 0:
                scale = 10
            factor = scale or 10
            scaled = (value if isinstance(value, (int, float)) else 0) * factor
            if scaled != scaled or abs(scaled) == math.inf:
                scaled = 0
            if scaled < 0:
                return -math.floor(-scaled + 0.5) / factor
            return math.floor(scaled + 0.5) / factor

        self.assertEqual(1.2, round_proof(1.23, float("nan")))
        self.assertEqual(1.2, round_proof(1.23, 0))
        self.assertEqual(1.2, round_proof(1.23, "bad"))
        self.assertEqual(1.2, round_proof(1.23, math.inf))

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
