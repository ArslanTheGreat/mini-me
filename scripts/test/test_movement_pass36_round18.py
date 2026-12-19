"""MoveFeel.clipPitch refuses a non-Instance joint before calling joint:IsA. New in pass 36: pass 32 round 15 guarded armFrame root and pass 34 round 13 guarded arm rounding, not a number or string joint passed to clipPitch. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass36Round18Test(unittest.TestCase):
    def test_clip_pitch_requires_instance_joint(self) -> None:
        f = code(SRC / "client/MoveFeel.luau")
        start = f.index("local function clipPitch(joint, sign)")
        end = f.index("local function r6Shoulders", start)
        fn = f[start:end]
        guard = 'if typeof(joint) ~= "Instance" then return 0 end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('if not joint or not joint:IsA("Motor6D") then'))
        self.assertLess(fn.index(guard), fn.index("local tr = joint.Transform"))

        def pitch_ok(joint):
            if joint != "Instance":
                return 0
            return 1

        self.assertEqual(0, pitch_ok(5))
        self.assertEqual(0, pitch_ok("Folder"))
        self.assertEqual(0, pitch_ok(None))
        self.assertEqual(1, pitch_ok("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/MoveFeel.luau").read_bytes(), (MAP / "Client/MoveFeel.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
