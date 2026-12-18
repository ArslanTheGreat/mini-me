"""Movement audit pass 48 round 11: Landing.start watch requires a BasePart root before Position and velocity (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass48Round11Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        s = code(SRC / "shared/Landing.luau")
        start = s.index("local function watch(char)", s.index("function Landing.start"))
        fn = s[start:s.index("player.CharacterAdded:Connect(watch)", start)]
        guard = 'if not root:IsA("BasePart") then return end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index('local root = char:WaitForChild("HumanoidRootPart")'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("state.lastY = root.Position.Y"))
        self.assertLess(fn.index(guard), fn.index("root.AssemblyLinearVelocity.Y"))
        def root_ok(is_part):
            if not is_part:
                return False
            return True
        self.assertFalse(root_ok(False))
        self.assertTrue(root_ok(True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Landing.luau").read_bytes(), (MAP / "Shared/Landing.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
