"""SprintWind.follow refuses a non-finite root position before CFrame.lookAt. New in pass 33: pass 32 round 19 guarded the root BasePart, not a NaN or infinite position; lookAt built a bad frame. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass33Round09Test(unittest.TestCase):
    def test_follow_guards_root_position(self) -> None:
        s = code(SRC / "client/SprintWind.luau")
        start = s.index("local function follow()")
        end = s.index("local function startFollow", start)
        fn = s[start:end]
        self.assertIn('if host and host.Parent == character and root and root:IsA("BasePart") then', fn)
        pos = "local pos = root.Position; if pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then return end"
        self.assertIn(pos, fn)
        self.assertIn("host.CFrame = CFrame.lookAt(pos, pos + dir)", fn)
        self.assertLess(fn.index('root:IsA("BasePart")'), fn.index(pos))
        self.assertLess(fn.index(pos), fn.index("local dir = movementDirection(root)"))

        def finite(pos):
            return pos is not None and all(isinstance(v, (int, float)) and not isinstance(v, bool) and v == v and abs(v) != float("inf") for v in pos)

        self.assertFalse(finite((float("nan"), 0, 0)))
        self.assertFalse(finite((0, float("inf"), 0)))
        self.assertTrue(finite((1.0, 2.0, 3.0)))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/SprintWind.luau").read_bytes(), (MAP / "Client/SprintWind.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
