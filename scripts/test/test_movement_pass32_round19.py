"""SprintWind.follow requires HumanoidRootPart to be a BasePart before movementDirection reads its velocity and LookVector. New in pass 32: pass 31 round 20 guarded buildHost root, not the follow loop; a Folder named HumanoidRootPart passed the truthy check and errored on AssemblyLinearVelocity. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass32Round19Test(unittest.TestCase):
    def test_follow_requires_base_part_root(self) -> None:
        w = code(SRC / "client/SprintWind.luau")
        start = w.index("local function follow()")
        end = w.index("local function startFollow", start)
        fn = w[start:end]
        guard = 'if host and host.Parent == character and root and root:IsA("BasePart") then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("movementDirection(root)"))

        def follow_ok(host, parent, character, root, is_base_part):
            if not (host and parent == character and root):
                return False
            return is_base_part

        self.assertFalse(follow_ok(True, "char", "char", "folder", False))
        self.assertTrue(follow_ok(True, "char", "char", "root", True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/SprintWind.luau").read_bytes(),
            (MAP / "Client/SprintWind.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
