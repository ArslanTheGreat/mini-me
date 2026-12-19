"""PlayerMoves.probeClimbWall refuses non-Instance hum, root or character before the finite vector and raycast reads. New in pass 36: pass 29 round 14 and pass 32 round 17 guarded non-finite and huge reveal geometry, not a number or string character/root that errored FindFirstChildClass and params. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass36Round07Test(unittest.TestCase):
    def test_probe_climb_wall_requires_instances(self) -> None:
        m = code(SRC / "client/PlayerMoves.luau")
        climb = m[m.index("local function probeClimbWall"):m.index("local function writeParkour")]
        guard = 'if typeof(hum) ~= "Instance" or typeof(root) ~= "Instance" or typeof(character) ~= "Instance" then return nil end'
        self.assertIn(guard, climb)
        self.assertLess(climb.index(guard), climb.index("local function finiteNumber"))
        self.assertLess(climb.index(guard), climb.index("if not finiteVector(root.Position)"))

        def probe_ok(hum, root, character):
            if not (hum == "Instance" and root == "Instance" and character == "Instance"):
                return None
            return "ok"

        self.assertIsNone(probe_ok(5, "Instance", "Instance"))
        self.assertIsNone(probe_ok("Instance", "Folder", "Instance"))
        self.assertIsNone(probe_ok("Instance", "Instance", {"x": 1}))
        self.assertEqual("ok", probe_ok("Instance", "Instance", "Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/PlayerMoves.luau").read_bytes(), (MAP / "Client/PlayerMoves.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
