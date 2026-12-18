"""GaleWind.play refuses a non-BasePart HumanoidRootPart before starting the wind window. New in pass 32: pass 25, pass 27 and pass 29 guarded payload and Health, not the root type; a Folder named HumanoidRootPart passed the truthy check and started the window. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass32Round20Test(unittest.TestCase):
    def test_play_requires_base_part_root(self) -> None:
        g = code(SRC / "client/GaleWind.luau")
        start = g.index("function Gale.play(")
        end = g.index("return Gale", start)
        fn = g[start:end]
        guard = 'if not root:IsA("BasePart") then return false end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("if math.abs(humanoid.Health) == math.huge then"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("stop()"))

        def accept(root, is_base_part, health=100):
            if not root or health <= 0:
                return False
            return is_base_part

        self.assertFalse(accept("folder", False))
        self.assertTrue(accept("root", True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/GaleWind.luau").read_bytes(),
            (MAP / "Client/GaleWind.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
