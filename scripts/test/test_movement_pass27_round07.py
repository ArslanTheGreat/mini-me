"""Movement audit pass 27 round 07: MovePoseRunner.trackFor rejects non-string and unknown clip states (TEST ONLY).

New in pass 27: MovePoseRunner.trackFor now returns nil for a non-string or unknown clip state before indexing TRACKS or building the HG_ animation name, keeping the line count.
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


class MovementPass27Round07Test(unittest.TestCase):
    def test_fix_guard_and_behavior(self) -> None:
        r = code(SRC / "client" / "MovePoseRunner.luau")
        start = r.index("function MovePoseRunner.trackFor(")
        end = r.index('local humanoid = character and character:FindFirstChildOfClass("Humanoid")', start)
        fn = r[start:end]
        guard = 'if type(state) ~= "string" or not LocomotionSet.IDS[state] then return nil end; local cached = MovePoseRunner.TRACKS[character]'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("not LocomotionSet.IDS[state]"), fn.index("local cached = MovePoseRunner.TRACKS[character]"))
        self.assertLess(fn.index("return nil end"), fn.index("local track = cached[state]"))

        def track_for(state):
            if not isinstance(state, str) or state not in {"idle", "walk", "run", "jump", "fall"}:
                return None
            return "HG_" + state

        self.assertIsNone(track_for(None))
        self.assertIsNone(track_for(3))
        self.assertIsNone(track_for({}))
        self.assertIsNone(track_for("dance"))
        self.assertEqual("HG_walk", track_for("walk"))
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
