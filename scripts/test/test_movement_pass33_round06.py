"""FootDust.step refuses a HumanoidRootPart that is not a BasePart before reading its Position. New in pass 33: pass 31 round 13-16 guarded landed fallHeight, not the FootDust step root type. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass33Round06Test(unittest.TestCase):
    def test_step_requires_basepart_root(self) -> None:
        f = code(SRC / "client/FootDust.luau")
        start = f.index("local function step(dt: number)")
        end = f.index("local running = false", start)
        fn = f[start:end]
        block = 'if not root:IsA("BasePart") then\n\t\tstate.clock = 0\n\t\tresetAir()\n\t\tstate.humanoid = nil\n\t\tstopStepSounds()\n\t\treturn\n\tend'
        self.assertIn(block, fn)
        self.assertLess(fn.index("if not (character and humanoid and root) then"), fn.index(block))
        self.assertLess(fn.index(block), fn.index("if humanoid ~= state.humanoid then"))

        def ok(character, humanoid, root, root_is_basepart):
            if not (character and humanoid and root):
                return False
            if root_is_basepart is not True:
                return False
            return True

        self.assertFalse(ok("c", "h", "folder", False))
        self.assertTrue(ok("c", "h", "part", True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootDust.luau").read_bytes(), (MAP / "Client/FootDust.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
