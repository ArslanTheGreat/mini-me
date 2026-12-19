"""FootDust.landed sanitizes a non-number, NaN, infinite or negative fallHeight before the land dust maths. New in pass 31: pass 30 round 16 guarded showCrater fallHeight only; landed capped and formatted the raw value first. (TEST ONLY)."""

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


class MovementPass31Round16Test(unittest.TestCase):
    def test_landed_sanitizes_fall_height(self) -> None:
        d = code(SRC / "client/FootDust.luau")
        start = d.index("local function landed(")
        end = d.index("local function resetAir", start)
        fn = d[start:end]
        guard = 'if type(fallHeight) ~= "number" or fallHeight ~= fallHeight or math.abs(fallHeight) == math.huge or fallHeight < 0 then fallHeight = 0 end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local capped = math.min(fallHeight, CONFIG.landCap)"))

        def clean(v):
            if not isinstance(v, (int, float)) or v != v or abs(v) == math.inf or v < 0:
                return 0
            return v

        self.assertEqual(0, clean("bad"))
        self.assertEqual(0, clean(float("nan")))
        self.assertEqual(0, clean(math.inf))
        self.assertEqual(12, clean(12))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/FootDust.luau").read_bytes(),
            (MAP / "Client/FootDust.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
