"""Movement audit pass 47 round 08: Locomotion.report requires an Instance humanoid (TEST ONLY).

New in pass 08: Locomotion.report checks only that humanoid is truthy before reading WalkSpeed; a non-Instance value from a stale build errors in the report.
"""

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


class MovementPass47Round08Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/Locomotion.luau')
        start = p.index('local function report()')
        end = p.index('local function build', start)
        fn = p[start:end]
        guard = 'if typeof(humanoid) ~= "Instance" then return end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local walkSpeed = finite(humanoid.WalkSpeed)"))
        def reports(humanoid):
            if humanoid is None or humanoid != "Instance":
                return False
            return True
        self.assertFalse(reports("Folder"))
        self.assertFalse(reports(None))
        self.assertTrue(reports("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/Locomotion.luau').read_bytes(), (MAP / 'Client/Locomotion.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
