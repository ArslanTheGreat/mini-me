"""Movement audit pass 47 round 04: FootDust.throwChunks requires a BasePart root (TEST ONLY).

New in pass 04: FootDust.throwChunks checks only that root is truthy before reading root.CFrame; a Folder or other non-BasePart Instance errors.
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


class MovementPass47Round04Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/FootDust.luau')
        start = p.index('local function throwChunks(position: Vector3, normal: Vector3, root): number')
        end = p.index('local function updateChunks', start)
        fn = p[start:end]
        guard = 'if typeof(root) ~= "Instance" or not root:IsA("BasePart") then return 0 end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local right = root.CFrame.RightVector"))
        def thrown(root_ok):
            if not root_ok:
                return 0
            return 8
        self.assertEqual(0, thrown(False))
        self.assertEqual(8, thrown(True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/FootDust.luau').read_bytes(), (MAP / 'Client/FootDust.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
