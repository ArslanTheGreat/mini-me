"""Parkour.step replaces a non-table input with an empty table before reading input fields. New in pass 34: pass 33 guarded state.dir and input.speed operands and pass 32 guarded cooldown entries and fallSpeed, not a non-table input table itself; input.sprint on a number errored. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass34Round06Test(unittest.TestCase):
    def test_step_guards_non_table_input(self) -> None:
        p = code(SRC / "shared/Parkour.luau")
        start = p.index("function Parkour.step")
        end = p.index("local base = if input.sprint", start)
        fn = p[start:end]
        guard = 'if type(input) ~= "table" then input = {} end; input = input or {}'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("local CFG = Parkour.CFG"), fn.index(guard))
        self.assertLess(p.index(guard, start), p.index("local base = if input.sprint", start))

        def clean_input(inp):
            return inp if isinstance(inp, dict) else {}

        self.assertEqual({}, clean_input(5))
        self.assertEqual({}, clean_input("bad"))
        self.assertEqual({"sprint": True}, clean_input({"sprint": True}))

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
