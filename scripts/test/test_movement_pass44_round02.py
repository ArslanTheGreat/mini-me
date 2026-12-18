"""MovePose.alpha rejects an infinite dt instead of returning full alpha. New in pass 44: pass 25 and 32 guarded non-finite seconds and non-number dt, not infinite dt."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass44Round02Test(unittest.TestCase):

    def test_alpha_rejects_infinite_dt(self) -> None:
        s = code(SRC / "shared/MovePose.luau")
        fn = s[s.index("function MovePose.alpha"):s.index("function MovePose.ease(")]
        guard = "if math.abs(dt) == math.huge then return 0 end"
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if type(seconds)"))
        self.assertGreater(fn.index(guard), fn.index('if type(dt) ~= "number" then return 0 end'))
        def alpha(dt, seconds=0.18):
            if not isinstance(dt, (int, float)) or isinstance(dt, bool):
                return 0.0
            if not dt or dt != dt or dt <= 0 or abs(dt) == float("inf"):
                return 0.0
            return 1 - 0.1 ** (dt / seconds)
        self.assertEqual(0.0, alpha(float("inf")))
        self.assertAlmostEqual(1 - 0.1 ** ((1 / 60) / 0.18), alpha(1 / 60), places=9)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/MovePose.luau").read_bytes(), (MAP / "Shared/MovePose.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
