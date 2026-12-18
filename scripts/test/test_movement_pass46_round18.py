"""PlayerMoves.forwardHeld refuses a non-Instance humanoid before MoveDirection read. New in pass 46: pass 44 guarded forwardHeld magnitude; this edge was still open. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass46Round18Test(unittest.TestCase):

    def test_forward_held_requires_instance_humanoid(self) -> None:
        s = code(SRC / "client/PlayerMoves.luau")
        fn = s[s.index("local function forwardHeld(hum)"):s.index("local function isGrounded")]
        guard = 'if typeof(hum) ~= "Instance" then return false end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local moveMag = hum.MoveDirection.Magnitude"))
        def held(h):
            if h != "Instance":
                return False
            return True
        self.assertFalse(held(5))
        self.assertFalse(held(None))
        self.assertTrue(held("Instance"))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/PlayerMoves.luau").read_bytes(), (MAP / "Client/PlayerMoves.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
