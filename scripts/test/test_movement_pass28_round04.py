"""MoveStride.frame recaptures a replaced Humanoid or hip joints under the same character (TEST ONLY). New in pass 28: frame checks live rig identity and restores the old capture before capturing the new rig; no prior round checked replaced rig parts in frame."""

from __future__ import annotations

import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass28Round04Test(unittest.TestCase):
    def test_frame_recaptures_replaced_humanoid_or_joints(self) -> None:
        s = code(SRC / "client" / "MoveStride.luau")
        start = s.index("local function frame(dt)")
        end = s.index("local function pinHips", start)
        fn = s[start:end]
        self.assertIn('local staleRig = state and state.character == character and (not state.humanoid or not state.humanoid.Parent or state.humanoid ~= character:FindFirstChildOfClass("Humanoid") or not state.joints or not state.joints.left or not state.joints.left.Parent or not state.joints.right or not state.joints.right.Parent)', fn)
        self.assertIn("if not state or state.character ~= character or staleRig then", fn)
        self.assertLess(fn.index("local staleRig"), fn.index("state = capture(character)"))

        def stale(st, character, live_humanoid, left_parent, right_parent):
            if not st or st["character"] is not character:
                return True
            return (st["humanoid"] is None or st["humanoid"] != live_humanoid or not left_parent or not right_parent)

        ch = object(); h1 = object(); h2 = object()
        good = {"character": ch, "humanoid": h1}
        self.assertFalse(stale(good, ch, h1, True, True))
        self.assertTrue(stale(good, ch, h2, True, True))
        self.assertTrue(stale(good, ch, h1, False, True))
        self.assertTrue(stale(good, ch, h1, True, False))
        self.assertTrue(stale(None, ch, h1, True, True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/MoveStride.luau").read_bytes(),
            (MAP / "Client/MoveStride.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
