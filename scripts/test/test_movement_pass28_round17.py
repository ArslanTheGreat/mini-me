"""StancePoseRunner.frame recaptures a replaced Humanoid, root or hip joints under the same character (TEST ONLY). New in pass 28: frame checks live rig identity before reusing the state; pass 27 round 13 guarded publish HipHeight and round 19 trimmed Parkour input, not replaced rig parts."""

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


class MovementPass28Round17Test(unittest.TestCase):
    def test_frame_recaptures_replaced_humanoid_or_joints(self) -> None:
        s = code(SRC / "client" / "StancePoseRunner.luau")
        start = s.index("local function frame(_dt)")
        end = s.index("player.CharacterRemoving:Connect", start)
        fn = s[start:end]
        guard = 'local staleRig = state and state.character == character and (not state.humanoid or not state.humanoid.Parent or state.humanoid ~= character:FindFirstChildOfClass("Humanoid") or not state.joints or not state.joints.root or not state.joints.root.Parent or not state.joints.leftHip or not state.joints.leftHip.Parent or not state.joints.rightHip or not state.joints.rightHip.Parent)'
        self.assertIn(guard, fn)
        self.assertIn("if not state or state.character ~= character or staleRig then", fn)
        self.assertLess(fn.index("local staleRig"), fn.index("state = capture(character)"))

        def stale(st, ch, live_h, root_p, left_p, right_p):
            if not st or st["character"] is not ch:
                return True
            return (not st["humanoid_p"] or st["humanoid"] != live_h or not root_p or not left_p or not right_p)

        ch = object(); h1 = object(); h2 = object()
        good = {"character": ch, "humanoid": h1, "humanoid_p": True}
        self.assertFalse(stale(good, ch, h1, True, True, True))
        self.assertTrue(stale(good, ch, h2, True, True, True))
        self.assertTrue(stale(good, ch, h1, False, True, True))
        self.assertTrue(stale(good, ch, h1, True, False, True))
        self.assertTrue(stale(good, ch, h1, True, True, False))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/StancePoseRunner.luau").read_bytes(),
            (MAP / "Client/StancePoseRunner.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
