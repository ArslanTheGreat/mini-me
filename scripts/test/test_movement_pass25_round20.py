"""Movement audit pass 25 round 20: PlayerMoves clears a stale jump intent on its early guards (TEST ONLY).

New in pass 25: when stepSprint returns early on a missing, dead, seated or PlatformStand body,
or on a non-number Health, it now drops the pending parkourJump edge so a jump pressed before
death or a seat cannot fire a vault or slide jump after respawn.
"""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass25Round20Test(unittest.TestCase):
    def test_step_sprint_early_guards_clear_parkour_jump(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        start = m.index("local function stepSprint(dt)")
        end = m.index("local character = player.Character", start)
        fn = m[start:end]
        self.assertEqual(3, fn.count("parkourJump = false"), fn)
        self.assertIn('player:SetAttribute("HG_SprintBurst", 0)', fn)
        first_return = fn.index("return")
        self.assertLess(fn.index("parkourJump = false"), first_return)
        second = fn.index('if type(hum.Health) ~= "number" then')
        self.assertLess(second, fn.index("parkourJump = false", second))
        self.assertLess(fn.index("parkourJump = false", second), fn.index("return", second))

        def step_guard(jump, health, gone=False, dead=False, seated=False):
            if gone or dead or seated or not isinstance(health, (int, float)) or health <= 0:
                return False, False
            return jump, True

        self.assertEqual((False, False), step_guard(True, "100"))
        self.assertEqual((False, False), step_guard(True, 100, seated=True))
        self.assertEqual((True, True), step_guard(True, 100))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "PlayerMoves.luau").read_bytes(),
            (MAP / "Client" / "PlayerMoves.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
