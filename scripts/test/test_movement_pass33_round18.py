"""Parkour.unit reads move.x and move.z only from a number or string before tonumber. New in pass 33: pass 31 round 07-12 scaled the unit for huge numbers, not a table or boolean operand passed to tonumber. (TEST ONLY)."""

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


class MovementPass33Round18Test(unittest.TestCase):
    def test_unit_guards_operand_types(self) -> None:
        p = code(SRC / "shared/Parkour.luau")
        start = p.index("local function unit(move)")
        end = p.index("local function clampSpeed", start)
        fn = p[start:end]
        self.assertIn("local rx, rz = move and move.x, move and move.z", fn)
        self.assertIn("local x = if type(rx) == \"number\" or type(rx) == \"string\" then tonumber(rx) or 0 else 0; if x ~= x or math.abs(x) == math.huge then x = 0 end", fn)
        self.assertIn("local z = if type(rz) == \"number\" or type(rz) == \"string\" then tonumber(rz) or 0 else 0; if z ~= z or math.abs(z) == math.huge then z = 0 end", fn)
        self.assertNotIn("tonumber(move and move.x)", fn)
        self.assertNotIn("tonumber(move and move.z)", fn)

        def unit(move):
            def one(raw):
                if not isinstance(raw, bool) and isinstance(raw, (int, float, str)):
                    try:
                        v = float(raw)
                    except ValueError:
                        return 0.0
                    if v != v or abs(v) == math.inf:
                        return 0.0
                    return v
                return 0.0
            if not isinstance(move, dict):
                return None
            x, z = one(move.get("x")), one(move.get("z"))
            scale = max(abs(x), abs(z))
            if scale <= 0:
                return None
            return {"x": x / scale, "z": z / scale}

        self.assertIsNone(unit({"x": {}, "z": True}))
        self.assertIsNone(unit("bad"))
        self.assertEqual({"x": 1.0, "z": 0.0}, unit({"x": "5", "z": 0}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Parkour.luau").read_bytes(), (MAP / "Shared/Parkour.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
