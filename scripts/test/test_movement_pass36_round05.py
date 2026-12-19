"""PlayerMoves.writeParkour replaces a non-string plan.climbPhase with none before publishing HG_ClimbPhase. New in pass 36: earlier passes guarded plan stance, numbers and non-table plan, not a table climbPhase that errored SetAttribute. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass36Round05Test(unittest.TestCase):
    def test_write_parkour_sanitizes_climb_phase(self) -> None:
        m = code(SRC / "client/PlayerMoves.luau")
        block = m[m.index("local function writeParkour"):m.index("local function stepSprint")]
        line = 'local phase = plan.climbPhase or "none"; if type(phase) ~= "string" then phase = "none" end'
        self.assertIn(line, block)
        self.assertLess(block.index(line), block.index('SetAttribute("HG_ClimbPhase", phase)'))

        def safe_phase(value):
            phase = value if value else "none"
            if not isinstance(phase, str):
                phase = "none"
            return phase

        self.assertEqual("none", safe_phase({"bad": True}))
        self.assertEqual("none", safe_phase(True))
        self.assertEqual("none", safe_phase(None))
        self.assertEqual("climb", safe_phase("climb"))
        self.assertEqual("mantle", safe_phase("mantle"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/PlayerMoves.luau").read_bytes(), (MAP / "Client/PlayerMoves.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
