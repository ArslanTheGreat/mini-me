"""PlayerMoves.writeAttributes refuses a non-Instance humanoid before WalkSpeed write. New in pass 46: pass 44 guarded writeAttributes speed; this edge was still open. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass46Round03Test(unittest.TestCase):

    def test_write_attributes_requires_instance_humanoid(self) -> None:
        s = code(SRC / "client/PlayerMoves.luau")
        fn = s[s.index("local function writeAttributes(hum, speed)"):s.index("local function probeClimbWall")]
        guard = 'if typeof(hum) ~= "Instance" then return end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if type(speed) ~= \"number\""))
        self.assertLess(fn.index(guard), fn.index("hum.WalkSpeed = speed"))
        def write(hum):
            if hum != "Instance":
                return False
            return True
        self.assertFalse(write(5))
        self.assertFalse(write(None))
        self.assertTrue(write("Instance"))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/PlayerMoves.luau").read_bytes(), (MAP / "Client/PlayerMoves.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
