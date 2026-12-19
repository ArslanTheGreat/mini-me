"""FootIK.step requires the root, foot and torso to be BaseParts before reading their Position. New in pass 34: pass 30 guarded a non-table state, pass 32 guarded stored weight range and pass 33 did not touch FootIK; a Folder rig part passed the Parent check and errored on Position. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass34Round08Test(unittest.TestCase):
    def test_step_requires_base_part_rig_parts(self) -> None:
        s = code(SRC / "client/FootIK.luau")
        start = s.index("function FootIK.step")
        end = s.index("function FootIK.start", start)
        fn = s[start:end]
        guard = 'if not (root:IsA("BasePart") and foot:IsA("BasePart") and torso:IsA("BasePart")) then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("if not (root and foot and torso and foot.Parent and torso.Parent) then"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("local from = root.Position"))

        def ok(root_base, foot_base, torso_base):
            return root_base and foot_base and torso_base

        self.assertFalse(ok(False, True, True))
        self.assertFalse(ok(True, False, True))
        self.assertFalse(ok(True, True, False))
        self.assertTrue(ok(True, True, True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/FootIK.luau").read_bytes(),
            (MAP / "Client/FootIK.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
