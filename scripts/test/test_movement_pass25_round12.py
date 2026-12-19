"""Movement audit pass 25 round 12: StancePoseRunner.round2 rejects non-finite values (TEST ONLY).

New in pass 25: the crouch and prone stance proof attributes now round a NaN or infinite value
to 0 instead of writing NaN to HG_StancePoseRootY/TorsoY/HeadY/Height/LegBottom/HipHeight.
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


class MovementPass25Round12Test(unittest.TestCase):
    def test_round2_rejects_nonfinite(self) -> None:
        s = code(SRC / "client" / "StancePoseRunner.luau")
        start = s.index("local function round2")
        end = s.index("local function findJoints", start)
        fn = s[start:end]
        self.assertIn('if type(value) ~= "number" or value ~= value or math.abs(value) == math.huge then', fn)
        self.assertIn("return 0", fn)
        self.assertLess(fn.index("return 0"), fn.index("math.floor(value * 100 + 0.5)"))

        def round2(value):
            if not isinstance(value, (int, float)) or value != value or abs(value) == math.inf:
                return 0
            return math.floor(value * 100 + 0.5) / 100

        self.assertEqual(0, round2(float("nan")))
        self.assertEqual(0, round2(math.inf))
        self.assertEqual(0, round2("bad"))
        self.assertEqual(3.56, round2(3.56))
        self.assertEqual(-1.2, round2(-1.204))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "StancePoseRunner.luau").read_bytes(),
            (MAP / "Client" / "StancePoseRunner.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
