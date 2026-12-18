"""FootIK.step refuses non-Instance control, target or attachment before writing their CFrame or Enabled. New in pass 36: no earlier pass guarded the IK control trio; a string target passed the truthy check and errored on CFrame. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass36Round13Test(unittest.TestCase):
    def test_step_requires_instance_ik_control_trio(self) -> None:
        s = code(SRC / "client/FootIK.luau")
        start = s.index("function FootIK.step")
        end = s.index("function FootIK.start", start)
        fn = s[start:end]
        guard = 'if typeof(control) ~= "Instance" or typeof(target) ~= "Instance" or typeof(attachment) ~= "Instance" then return false end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("if not (control and target and attachment) then"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("target.CFrame = CFrame.new(place)"))

        def trio_ok(control, target, attachment):
            if not (control and target and attachment):
                return False
            if not (control == "Instance" and target == "Instance" and attachment == "Instance"):
                return False
            return True

        self.assertFalse(trio_ok("Instance", "string", "Instance"))
        self.assertFalse(trio_ok("Instance", "Instance", 5))
        self.assertFalse(trio_ok(5, "Instance", "Instance"))
        self.assertTrue(trio_ok("Instance", "Instance", "Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootIK.luau").read_bytes(), (MAP / "Client/FootIK.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
