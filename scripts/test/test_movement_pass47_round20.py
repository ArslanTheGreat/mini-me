"""Movement audit pass 47 round 20: MoveClip.upgradePose falls back from a non-string name (TEST ONLY).

New in pass 20: MoveClip.upgradePose indexes UPGRADE_NUMBERS with name before checking its type; a table or number name errors or returns nil for an otherwise valid walk pose.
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


class MovementPass47Round20Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'shared/MoveClip.luau')
        start = p.index('function MoveClip.upgradePose(name: string, p: number, dir)')
        end = p.index('MoveClip.DIRECTIONS', start)
        fn = p[start:end]
        guard = 'if type(name) ~= "string" then name = "walk" end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local n = MoveClip.UPGRADE_NUMBERS[name]"))
        def pose(name):
            if not isinstance(name, str):
                name = "walk"
            rows = {"walk": {"hip": 30}}
            return rows.get(name)
        self.assertEqual({"hip": 30}, pose({}))
        self.assertEqual({"hip": 30}, pose(5))
        self.assertIsNone(pose("missing"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'shared/MoveClip.luau').read_bytes(), (MAP / 'Shared/MoveClip.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
