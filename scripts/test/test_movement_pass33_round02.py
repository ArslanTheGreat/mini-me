"""Parkour.step replaces a non-table or corrupt state.dir with the forward fallback table. New in pass 33: pass 31 round 07-12 rewrote unit scaling and state.mode, not the stored state.dir. (TEST ONLY)."""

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


class MovementPass33Round02Test(unittest.TestCase):
    def test_step_normalizes_state_dir(self) -> None:
        p = code(SRC / "shared/Parkour.luau")
        start = p.index("function Parkour.step")
        end = p.index("return Parkour", start)
        fn = p[start:end]
        guard = "if type(dir) ~= \"table\" then dir = { x = 0, z = -1 } end; local rx, rz = dir.x, dir.z; local ddx = if type(rx) == \"number\" or type(rx) == \"string\" then tonumber(rx) or 0 else 0; local ddz = if type(rz) == \"number\" or type(rz) == \"string\" then tonumber(rz) or 0 else 0; if ddx ~= ddx or ddz ~= ddz or math.abs(ddx) == math.huge or math.abs(ddz) == math.huge then ddx, ddz = 0, -1 end; if ddx == 0 and ddz == 0 then ddx, ddz = 0, -1 end; dir = { x = ddx, z = ddz }"
        self.assertIn(guard, fn)
        self.assertLess(fn.index("local dir = unit(input.move) or state.dir"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("state.dir = dir"))

        def clean(raw):
            if not isinstance(raw, dict):
                raw = {"x": 0, "z": -1}
            rx = raw.get("x")
            rz = raw.get("z")
            ddx = (rx if isinstance(rx, str) else rx or 0) if not isinstance(rx, bool) and isinstance(rx, (int, float, str)) else 0
            ddz = (rz if isinstance(rz, str) else rz or 0) if not isinstance(rz, bool) and isinstance(rz, (int, float, str)) else 0
            ddx = ddx if isinstance(ddx, (int, float)) else 0
            ddz = ddz if isinstance(ddz, (int, float)) else 0
            if ddx != ddx or ddz != ddz or abs(ddx) == math.inf or abs(ddz) == math.inf:
                ddx, ddz = 0, -1
            if ddx == 0 and ddz == 0:
                ddx, ddz = 0, -1
            return {"x": ddx, "z": ddz}

        self.assertEqual({"x": 0, "z": -1}, clean(7))
        self.assertEqual({"x": 0, "z": -1}, clean("bad"))
        self.assertEqual({"x": 0, "z": -1}, clean({"x": {}, "z": True}))
        self.assertEqual({"x": 0, "z": -1}, clean({"x": math.inf, "z": 1.0}))
        self.assertEqual({"x": 0, "z": -1}, clean({"x": 0, "z": 0}))
        self.assertEqual({"x": 0.5, "z": -0.5}, clean({"x": 0.5, "z": -0.5}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Parkour.luau").read_bytes(), (MAP / "Shared/Parkour.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
