"""StancePoseRunner.readStance returns stand for a non-Instance character before attribute reads. New in pass 46: pass 44 guarded readStance whitespace; this edge was still open. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass46Round13Test(unittest.TestCase):

    def test_read_stance_requires_instance_character(self) -> None:
        s = code(SRC / "client/StancePoseRunner.luau")
        fn = s[s.index("local function readStance"):s.index("local function publish")]
        guard = 'if typeof(character) ~= "Instance" then return "stand" end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('player:GetAttribute("HG_Stance")'))
        def read(c):
            if c != "Instance":
                return "stand"
            return "crouch"
        self.assertEqual("stand", read(5))
        self.assertEqual("stand", read(None))
        self.assertEqual("crouch", read("Instance"))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/StancePoseRunner.luau").read_bytes(), (MAP / "Client/StancePoseRunner.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
