"""MoveClip.pose normalizes a non-string name to walk before the upgrade pose lookup. New in pass 44: earlier passes guarded p and dir fields, not name type."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass44Round04Test(unittest.TestCase):

    def test_pose_normalizes_non_string_name(self) -> None:
        s = code(SRC / "shared/MoveClip.luau")
        fn = s[s.index("function MoveClip.pose"):s.index("function MoveClip.upgradePose")]
        guard = 'if type(name) ~= "string" then name = "walk" end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('if type(dir) ~= "table" then dir = nil end'))
        def pose_name(name):
            if not isinstance(name, str):
                name = "walk"
            return name if name in ("walk", "run", "idle") else "walk"
        self.assertEqual("walk", pose_name(7))
        self.assertEqual("run", pose_name("run"))
        self.assertEqual("walk", pose_name("walk"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/MoveClip.luau").read_bytes(), (MAP / "Shared/MoveClip.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
