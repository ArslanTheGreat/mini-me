"""MoveFeel.armFrame rejects a non-BasePart HumanoidRootPart before reading its assembly velocity. New in pass 32: pass 29 round 13 guarded the speed read and pass 31 round 19 guarded dt, not a Folder named HumanoidRootPart; root.AssemblyLinearVelocity errored. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass32Round15Test(unittest.TestCase):
    def test_arm_frame_requires_base_part_root(self) -> None:
        f = code(SRC / "client/MoveFeel.luau")
        start = f.index("local function armFrame(dt)")
        end = f.index("RunService:BindToRenderStep", start)
        fn = f[start:end]
        guard = 'if root and not root:IsA("BasePart") then root = nil end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index('local root = character:FindFirstChild("HumanoidRootPart")'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("if not humanoid or not root then"))
        self.assertLess(fn.index(guard), fn.index("root.AssemblyLinearVelocity"))

        def root_ok(root, is_base_part):
            if root and not is_base_part:
                root = None
            return root is not None

        self.assertFalse(root_ok("folder", False))
        self.assertTrue(root_ok("part", True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/MoveFeel.luau").read_bytes(),
            (MAP / "Client/MoveFeel.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
