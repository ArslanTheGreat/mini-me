"""Movement audit pass 47 round 18: MoveStride.writeLeg requires a table entry and string key (TEST ONLY).

New in pass 18: MoveStride.writeLeg guards offset, lifted and the axes, then indexes entry.joints[key]; a non-table entry or table key errors before the guard returns.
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


class MovementPass47Round18Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/MoveStride.luau')
        start = p.index('local function writeLeg(entry, key: string, offset: number, lifted: number, axisRight: number, axisForward: number)')
        end = p.index('local function frame(dt)', start)
        fn = p[start:end]
        guard = 'if type(entry) ~= "table" or type(key) ~= "string" then return end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local joint = entry.joints[key]"))
        def writable(entry, key):
            if not isinstance(entry, dict) or not isinstance(key, str):
                return False
            return True
        self.assertFalse(writable("bad", "left"))
        self.assertFalse(writable({}, {}))
        self.assertTrue(writable({"joints": {}}, "left"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/MoveStride.luau').read_bytes(), (MAP / 'Client/MoveStride.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
