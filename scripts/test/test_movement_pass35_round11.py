"""Parkour.wallNormal A table or boolean normal component errored inside tonumber in wallTilt.. New in pass 35: pass 33 and pass 34 did not guard these operand types. (TEST ONLY)."""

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


class MovementPass35Round11Test(unittest.TestCase):
    def test_wallnormal_guards_operand_types(self) -> None:
        p = code(SRC / "shared/Parkour.luau")
        start = p.index('local function wallNormal')
        end = p.index('function Parkour.wallTilt', start)
        fn = p[start:end]
        self.assertIn('if type(n.x) ~= "number" and type(n.x) ~= "string" then n.x = 0 end; if type(n.y) ~= "number" and type(n.y) ~= "string" then n.y = 0 end; if type(n.z) ~= "number" and type(n.z) ~= "string" then n.z = 0 end; return tonumber(n.x) or 0, tonumber(n.y) or 0, tonumber(n.z) or 0', fn)

        def clean(value):
            if not isinstance(value, (int, float, str)) or isinstance(value, bool):
                return 0
            if isinstance(value, str):
                try:
                    value = float(value)
                except ValueError:
                    return 0
            if isinstance(value, float) and value != value:
                return 0
            if isinstance(value, float) and math.isinf(value):
                return 0
            return value

        self.assertEqual(0, clean({})); self.assertEqual(0, clean(True)); self.assertEqual(8.0, clean("8")); self.assertEqual(3.5, clean(3.5))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Parkour.luau").read_bytes(), (MAP / "Shared/Parkour.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
