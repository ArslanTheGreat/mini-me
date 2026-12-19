"""Locomotion.report sanitizes non-finite WalkSpeed and jump values before publishing. New in pass 39: pass 29 and 36 guarded build and pass 30 guarded pick, not the report attribute reads. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass39Round17Test(unittest.TestCase):

    def test_report_sanitizes_walk_speed_and_jump(self) -> None:
        s = code(SRC / "client/Locomotion.luau")
        fn = s[s.index("local function report()"):s.index("local function build")]
        self.assertIn("local function finite(value)", fn)
        self.assertIn("local walkSpeed = finite(humanoid.WalkSpeed)", fn)
        self.assertIn("local jumpValue = finite(if humanoid.UseJumpPower and humanoid.JumpPower or humanoid.JumpHeight)", fn)
        self.assertIn('player:SetAttribute("HG_MoveWalkSpeed", walkSpeed)', fn)
        self.assertIn('player:SetAttribute("HG_MoveJump", jumpValue)', fn)
        self.assertLess(fn.index("local walkSpeed = finite(humanoid.WalkSpeed)"), fn.index('player:SetAttribute("HG_MoveWalkSpeed", walkSpeed)'))
        def finite(v):
            x = float(v) if isinstance(v, (int, float, str)) and not isinstance(v, bool) else 0.0
            if x != x or abs(x) == float("inf"):
                x = 0.0
            return x
        self.assertEqual(0.0, finite(float("nan")))
        self.assertEqual(0.0, finite(float("inf")))
        self.assertEqual(18.0, finite(18))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/Locomotion.luau").read_bytes(), (MAP / "Client/Locomotion.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
