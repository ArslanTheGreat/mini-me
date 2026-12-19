"""MovementClips.choose treats a non-Vector3 wishWorld or facing as zero instead of indexing a number. New in pass 30: pass 29 round 07 guarded the speed argument, not the vector arguments. (TEST ONLY)."""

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


class MovementPass30Round06Test(unittest.TestCase):
    def test_choose_guards_non_vector_wish_and_facing(self) -> None:
        p = code(SRC / "shared/MovementClips.luau")
        start = p.index("function MovementClips.choose")
        end = p.index("local playback", start)
        fn = p[start:end]
        needles = (
            'local wish = if type(wishWorld) == "userdata" or type(wishWorld) == "table" then wishWorld else nil',
            'local face = if type(facing) == "userdata" or type(facing) == "table" then facing else nil',
            'local fx = face and tonumber(face.X) or 0',
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def axis(obj, key):
            if isinstance(obj, (int, float, str)):
                return 0.0
            raw = getattr(obj, key, obj.get(key) if isinstance(obj, dict) else 0)
            return raw if isinstance(raw, (int, float)) and raw == raw and abs(raw) != math.inf else 0.0

        class V:
            X = 0.0
            Z = -1.0

        self.assertEqual(0.0, axis(5, "X"))
        self.assertEqual(0.0, axis("bad", "Z"))
        self.assertEqual(-1.0, axis(V(), "Z"))
        self.assertEqual(0.0, axis(float("nan"), "X"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/MovementClips.luau").read_bytes(),
            (MAP / "Shared/MovementClips.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
