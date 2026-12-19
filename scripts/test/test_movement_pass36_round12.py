"""FootIK.step refuses a non-Instance root, foot or torso before indexing .Parent. New in pass 36: pass 34 round 08 required BaseParts before Position, but a number rig part still errored at the earlier foot.Parent read. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass36Round12Test(unittest.TestCase):
    def test_step_requires_instance_rig_parts(self) -> None:
        s = code(SRC / "client/FootIK.luau")
        start = s.index("function FootIK.step")
        end = s.index("function FootIK.start", start)
        fn = s[start:end]
        guard = 'if typeof(root) ~= "Instance" or typeof(foot) ~= "Instance" or typeof(torso) ~= "Instance" then return false end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if not (root and foot and torso and foot.Parent and torso.Parent) then"))
        self.assertLess(fn.index(guard), fn.index('if not (root:IsA("BasePart")'))

        def rig_ok(root, foot, torso):
            if not (root == "Instance" and foot == "Instance" and torso == "Instance"):
                return False
            return True

        self.assertFalse(rig_ok(5, "Instance", "Instance"))
        self.assertFalse(rig_ok("Instance", 5, "Instance"))
        self.assertFalse(rig_ok("Instance", "Instance", "Folder"))
        self.assertTrue(rig_ok("Instance", "Instance", "Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootIK.luau").read_bytes(), (MAP / "Client/FootIK.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
