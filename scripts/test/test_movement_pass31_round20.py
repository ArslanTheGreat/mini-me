"""SprintWind.buildHost requires HumanoidRootPart to be a BasePart before reading its CFrame. New in pass 31: pass 30 round 10 guarded MovePoseRunner.attach root, not SprintWind buildHost; a Folder named HumanoidRootPart passed the truthy check and errored on root.CFrame. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass31Round20Test(unittest.TestCase):
    def test_build_host_requires_base_part_root(self) -> None:
        w = code(SRC / "client/SprintWind.luau")
        start = w.index("local function buildHost(character)")
        end = w.index("local function movementDirection", start)
        fn = w[start:end]
        guard = 'if not (character and root) or not root:IsA("BasePart") then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("host.CFrame = root.CFrame"))

        def accept(character, root, is_base_part):
            if not (character and root):
                return False
            if not is_base_part:
                return False
            return True

        self.assertFalse(accept("char", "folder", False))
        self.assertFalse(accept("char", None, False))
        self.assertTrue(accept("char", "root", True))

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
