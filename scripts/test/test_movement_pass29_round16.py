"""Locomotion.build requires HumanoidRootPart to be a BasePart before accepting a character (TEST ONLY). New in pass 29: pass 28 round 19 guarded FootIK.start root parts, not Locomotion.build. (TEST ONLY)."""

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


class MovementPass29Round16Test(unittest.TestCase):
    def test_build_requires_basepart_root(self) -> None:
        s = code(SRC / "client" / "Locomotion.luau")
        start = s.index("local function build(char)")
        end = s.index("local function _play", start)
        fn = s[start:end]
        self.assertIn('if not humanoid or not root or not root:IsA("BasePart") then', fn)

        def build(humanoid, root, root_is_basepart):
            if not humanoid or not root:
                return False
            if root_is_basepart is not True:
                return False
            return True

        self.assertFalse(build("h", "folder", False))
        self.assertFalse(build("h", None, False))
        self.assertFalse(build(None, "part", True))
        self.assertTrue(build("h", "part", True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/Locomotion.luau").read_bytes(),
            (MAP / "Client/Locomotion.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
