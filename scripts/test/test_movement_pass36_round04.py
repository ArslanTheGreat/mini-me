"""PlayerMoves.writeParkour defaults a non-string plan.mode to ground before publishing HG_ParkourMode. New in pass 36: pass 34 round 14 guarded a non-table plan, pass 32 guarded stance and pass 31 guarded plan numbers, not a table or boolean plan.mode passed to SetAttribute. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass36Round04Test(unittest.TestCase):
    def test_write_parkour_sanitizes_plan_mode(self) -> None:
        m = code(SRC / "client/PlayerMoves.luau")
        block = m[m.index("local function writeParkour"):m.index("local function stepSprint")]
        guard = 'local mode = if type(plan.mode) == "string" then plan.mode else "ground" end'
        self.assertIn(guard, block)
        self.assertNotIn('SetAttribute("HG_ParkourMode", plan.mode)', block)
        self.assertIn('SetAttribute("HG_ParkourMode", mode)', block)
        self.assertIn("local climbing = mode == \"climb\" or mode == \"mantle\"", block)
        self.assertIn("local vaulting = mode == \"vault\"", block)

        def safe_mode(value):
            return value if isinstance(value, str) else "ground"

        self.assertEqual("ground", safe_mode({"bad": True}))
        self.assertEqual("ground", safe_mode(True))
        self.assertEqual("climb", safe_mode("climb"))
        self.assertEqual("vault", safe_mode("vault"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/PlayerMoves.luau").read_bytes(), (MAP / "Client/PlayerMoves.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
