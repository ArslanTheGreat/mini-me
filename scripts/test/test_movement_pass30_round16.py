"""FootDust.showCrater rejects a non-number, NaN or infinite fallHeight before the minFall compare and size maths. New in pass 30: pass 16 guarded the landing air values and pass 21/26 pinned the minFall compare, not the fall height type. (TEST ONLY)."""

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


class MovementPass30Round16Test(unittest.TestCase):
    def test_show_crater_rejects_nonfinite_fall_height(self) -> None:
        p = code(SRC / "client/FootDust.luau")
        start = p.index("local function showCrater")
        end = p.index("local function landed", start)
        fn = p[start:end]
        needles = (
            'if type(fallHeight) ~= "number" or fallHeight ~= fallHeight or math.abs(fallHeight) == math.huge then return false end',
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def accept(fall_height):
            if not isinstance(fall_height, (int, float)) or fall_height != fall_height or abs(fall_height) == math.inf:
                return False
            return fall_height >= 8.0

        self.assertFalse(accept(float("nan")))
        self.assertFalse(accept(math.inf))
        self.assertFalse(accept("bad"))
        self.assertFalse(accept(4.0))
        self.assertTrue(accept(12.0))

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
