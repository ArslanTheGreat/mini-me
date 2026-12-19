"""Pass 41 round 18: PlayerMoves vault start dir.z treats table or boolean operands safely before tonumber, arithmetic or attribute writes. New in pass 41: not covered by passes 33-38. (TEST ONLY)."""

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


class MovementPass41Round18Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / "client/PlayerMoves.luau")
        start = p.index('local function stepSprint')
        end = p.index('local function press(on)', start)
        fn = p[start:end]
        self.assertIn('if type(dir.z) ~= "number" and type(dir.z) ~= "string" then dir.z = -1 end', fn)
        self.assertIn('dir.z = tonumber(dir.z) or -1; if dir.z ~= dir.z or math.abs(dir.z) == math.huge then dir.z = -1 end', fn)

        def clean(value):
            if not isinstance(value, (int, float, str)) or isinstance(value, bool):
                return 0
            if isinstance(value, str):
                try:
                    value = float(value)
                except ValueError:
                    return 0
            if isinstance(value, float) and (value != value or math.isinf(value)):
                return 0
            return value

        self.assertEqual(0, clean({}))
        self.assertEqual(0, clean(True))
        self.assertEqual(0, clean("bad"))
        self.assertEqual(8.0, clean("8"))
        self.assertEqual(3.5, clean(3.5))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/PlayerMoves.luau").read_bytes(), (MAP / "Client/PlayerMoves.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
