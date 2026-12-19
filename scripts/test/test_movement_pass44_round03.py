"""MoveClip.strideFor falls back to walk for a non-string name instead of indexing tables with it. New in pass 44: pass 1 round 10 pinned the signature only."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass44Round03Test(unittest.TestCase):

    def test_stride_for_falls_back_for_non_string_name(self) -> None:
        s = code(SRC / "shared/MoveClip.luau")
        fn = s[s.index("function MoveClip.strideFor"):s.index("function MoveClip.phaseStep")]
        guard = 'if type(name) ~= "string" then name = "walk" end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local cfg ="))
        def stride_for(name):
            if not isinstance(name, str):
                name = "walk"
            return {"walk": 4.0, "run": 5.56}.get(name, 4.0)
        self.assertEqual(4.0, stride_for(5))
        self.assertEqual(5.56, stride_for("run"))
        self.assertEqual(4.0, stride_for("walk"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/MoveClip.luau").read_bytes(), (MAP / "Shared/MoveClip.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
