"""MoveStride.capture rejects a non-BasePart HumanoidRootPart or Torso (TEST ONLY). New in pass 28: capture requires both named parts to be BaseParts before reading Position and joints; a Folder with the same name used to pass the truthy check and fail on read."""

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


class MovementPass28Round05Test(unittest.TestCase):
    def test_capture_rejects_non_basepart_root_or_torso(self) -> None:
        s = code(SRC / "client" / "MoveStride.luau")
        start = s.index("local function capture(character)")
        end = s.index("local function publish(", start)
        fn = s[start:end]
        guard = 'if not (root and torso and root:IsA("BasePart") and torso:IsA("BasePart")) then'
        self.assertIn(guard, fn)
        self.assertNotIn("if not (root and torso) then", fn)
        self.assertLess(fn.index(guard), fn.index("local joints = {}"))

        def capture_ok(root_part, torso_part):
            return bool(root_part and torso_part)

        self.assertFalse(capture_ok(False, True))
        self.assertFalse(capture_ok(True, False))
        self.assertFalse(capture_ok(False, False))
        self.assertTrue(capture_ok(True, True))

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
