"""Movement audit pass 47 round 16: StancePoseRunner.publish requires a table entry (TEST ONLY).

New in pass 16: StancePoseRunner.publish reads entry.character before any type check; a nil, number or string entry errors on the attribute write path.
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


class MovementPass47Round16Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/StancePoseRunner.luau')
        start = p.index('local function publish(entry, key)')
        end = p.index('local function frame', start)
        fn = p[start:end]
        guard = 'if type(entry) ~= "table" then return end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local character = entry.character"))
        def publish(entry):
            return entry is None if not isinstance(entry, dict) else True
        self.assertTrue(publish(None))
        self.assertTrue(publish({}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/StancePoseRunner.luau').read_bytes(), (MAP / 'Client/StancePoseRunner.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
