"""MovePoseRunner.flatYaw sanitizes a non-number, NaN or infinite fallback. New in pass 31: pass 24 guarded the camera look vector NaN path, not the fallback argument; a bad fallback returned a string or non-finite yaw. (TEST ONLY)."""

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


class MovementPass31Round14Test(unittest.TestCase):
    def test_flat_yaw_sanitizes_fallback(self) -> None:
        raw = (SRC / "client" / "MovePoseRunner.luau").read_text(encoding="utf-8")
        self.assertEqual(735, len(raw.splitlines()))
        r = code(SRC / "client" / "MovePoseRunner.luau")
        start = r.index("function MovePoseRunner.flatYaw")
        fn = r[start:]
        needle = "fallback = tonumber(fallback) or 0; if fallback ~= fallback or math.abs(fallback) == math.huge then fallback = 0 end; if not camera then"
        self.assertIn(needle, fn)
        self.assertLess(fn.index(needle), fn.index("local cframe = camera.CFrame"))

        def clean(v):
            f = v if isinstance(v, (int, float)) else 0
            if f != f or abs(f) == math.inf:
                f = 0
            return f

        self.assertEqual(0, clean("bad"))
        self.assertEqual(0, clean(float("nan")))
        self.assertEqual(0, clean(math.inf))
        self.assertEqual(-45, clean(-45))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/MovePoseRunner.luau").read_bytes(),
            (MAP / "Client/MovePoseRunner.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
