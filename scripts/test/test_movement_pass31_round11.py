"""Parkour.step resets a non-string, unknown or off state.mode to ground. New in pass 31: pass 30 round 20 guarded state.cooldown only; a corrupted mode fell through every branch and returned an unknown mode plan. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass31Round11Test(unittest.TestCase):
    def test_step_resets_corrupted_mode(self) -> None:
        p = code(SRC / "shared/Parkour.luau")
        start = p.index("function Parkour.step")
        fn = p[start:]
        guard = 'if type(state.mode) ~= "string" or not table.find(Parkour.MODES, state.mode) or state.mode == "off" then state.mode = "ground" end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('if state.mode == "ground" and not grounded then'))

        modes = ["ground", "air", "slide", "roll", "vault", "dash", "wallrun", "climb", "mantle", "crouch", "prone", "off"]

        def clean(mode):
            if not isinstance(mode, str) or mode not in modes or mode == "off":
                return "ground"
            return mode

        self.assertEqual("ground", clean(7))
        self.assertEqual("ground", clean("weird"))
        self.assertEqual("ground", clean("off"))
        self.assertEqual("air", clean("air"))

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
