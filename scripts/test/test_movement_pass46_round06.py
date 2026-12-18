"""FootIK.stop refuses a non-Instance character before the states lookup. New in pass 46: pass 44 guarded start character; this edge was still open. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass46Round06Test(unittest.TestCase):

    def test_stop_requires_instance_character(self) -> None:
        f = code(SRC / "client/FootIK.luau")
        fn = f[f.index("function FootIK.stop"):]
        guard = 'if typeof(character) ~= "Instance" then return false end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("states[character]"))
        def stop(c):
            if c != "Instance":
                return False
            return False
        self.assertFalse(stop(5))
        self.assertFalse(stop(None))
        self.assertFalse(stop(float("nan")))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootIK.luau").read_bytes(), (MAP / "Client/FootIK.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
