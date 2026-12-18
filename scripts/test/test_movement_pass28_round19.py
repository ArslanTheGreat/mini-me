"""FootIK.start rejects a non-BasePart HumanoidRootPart or Torso (TEST ONLY). New in pass 28: start requires both named parts to be BaseParts after the pass 27 health guards; a Folder with the same name passed the truthy rig test."""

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


class MovementPass28Round19Test(unittest.TestCase):
    def test_start_rejects_non_basepart_root_or_torso(self) -> None:
        f = code(SRC / "client" / "FootIK.luau")
        start = f.index("function FootIK.start(")
        end = f.index("FootIK.stop(character)", start)
        fn = f[start:end]
        guard = 'if not (humanoid and root and torso) or not root:IsA("BasePart") or not torso:IsA("BasePart") then'
        self.assertIn(guard, fn)
        self.assertIn('return nil, "no rig"', fn)
        self.assertLess(fn.index(guard), fn.index("humanoid.RigType"))
        self.assertLess(f.index("math.abs(humanoid.Health) == math.huge"), f.index("FootIK.stop(character)", start))

        def start(has_parts, health):
            if not has_parts:
                return "no rig"
            if not isinstance(health, (int, float)) or health != health or abs(health) == math.inf or health <= 0:
                return "dead"
            return "ok"

        self.assertEqual("no rig", start(False, 100))
        self.assertEqual("dead", start(True, math.inf))
        self.assertEqual("ok", start(True, 100))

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
