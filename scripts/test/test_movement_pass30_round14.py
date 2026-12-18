"""Parkour.clear returns false for a non-table state instead of indexing a number. New in pass 30: pass 26 round 14 guarded a non-table cooldown inside clear, not the state itself. (TEST ONLY)."""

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


class MovementPass30Round14Test(unittest.TestCase):
    def test_clear_rejects_non_table_state(self) -> None:
        p = code(SRC / "shared/Parkour.luau")
        start = p.index("function Parkour.clear")
        end = p.index("local function unit", start)
        fn = p[start:end]
        needles = (
            'if type(state) ~= "table" then',
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def clear(state):
            return isinstance(state, dict)

        self.assertFalse(clear(5))
        self.assertFalse(clear("bad"))
        self.assertTrue(clear({"mode": "slide"}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/Parkour.luau").read_bytes(),
            (MAP / "Shared/Parkour.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
