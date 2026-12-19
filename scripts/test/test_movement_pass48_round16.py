"""Movement audit pass 48 round 16: PlayerMoves.stepSprint requires a BasePart root before CFrame and velocity reads (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass48Round16Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        s = code(SRC / "client/PlayerMoves.luau")
        fn = s[s.index("local function stepSprint(dt)"):s.index("local function press(on)")]
        guard = 'if root and not root:IsA("BasePart") then root = nil end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index('local root = character and character:FindFirstChild("HumanoidRootPart")'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("local allowed = sprintAllowed(hum)"))
        self.assertLess(fn.index(guard), fn.index("local look = root.CFrame.LookVector"))
        def has_root(root):
            if root and root != "BasePart":
                root = None
            return root is not None
        self.assertFalse(has_root("Folder"))
        self.assertTrue(has_root("BasePart"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/PlayerMoves.luau").read_bytes(), (MAP / "Client/PlayerMoves.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
