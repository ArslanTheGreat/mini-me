"""Movement audit pass 27 round 12: FootIK.planted sanitizes a non-finite weight (TEST ONLY).

New in pass 27: FootIK.planted now treats a non-number, NaN or infinite weight as 0 before the planted compare, so a bad weight cannot keep a foot planted.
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


class MovementPass27Round12Test(unittest.TestCase):
    def test_fix_guard_and_behavior(self) -> None:
        f = code(SRC / "client" / "FootIK.luau")
        start = f.index("function FootIK.planted")
        end = f.index("function FootIK.plan(", start)
        fn = f[start:end]
        guard = 'if type(weight) ~= "number" or weight ~= weight or math.abs(weight) == math.huge then'
        self.assertIn(guard, fn)
        self.assertIn("weight = 0", fn)
        self.assertLess(fn.index(guard), fn.index('return weight > 0 and reason == "flat" and not airborne'))
        self.assertIn('return weight > 0 and reason == "flat" and not airborne', fn)

        def planted(weight, reason, airborne):
            if not isinstance(weight, (int, float)) or weight != weight or abs(weight) == math.inf:
                weight = 0.0
            return weight > 0 and reason == "flat" and not airborne

        for bad in [float("nan"), math.inf, -math.inf, "bad", None]:
            self.assertFalse(planted(bad, "flat", False))
        self.assertTrue(planted(0.5, "flat", False))
        self.assertFalse(planted(0.5, "flat", True))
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
