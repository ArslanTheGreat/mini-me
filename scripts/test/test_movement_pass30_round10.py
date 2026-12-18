"""MovePoseRunner.attach requires HumanoidRootPart to be a BasePart before building the runner. New in pass 30: pass 29 round 16 guarded Locomotion.build with the same rule, not the runner attach. (TEST ONLY)."""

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


class MovementPass30Round10Test(unittest.TestCase):
    def test_attach_requires_basepart_root(self) -> None:
        p = code(SRC / "client/MovePoseRunner.luau")
        start = p.index("function MovePoseRunner.attach")
        end = p.index("function MovePoseRunner.detach", start)
        fn = p[start:end]
        needles = (
            'if not root or not root:IsA("BasePart") then',
        )
        for needle in needles:
            self.assertIn(needle, fn)

        class Part:
            def IsA(self, kind):
                return kind == "BasePart"

        class Folder:
            def IsA(self, kind):
                return False

        def accept(root):
            if root is None or not root.IsA("BasePart"):
                return False
            return True

        self.assertFalse(accept(Folder()))
        self.assertFalse(accept(None))
        self.assertTrue(accept(Part()))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/MovePoseRunner.luau").read_bytes(),
            (MAP / "Client/MovePoseRunner.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
