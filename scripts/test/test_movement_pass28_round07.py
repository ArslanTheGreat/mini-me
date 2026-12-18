"""PlayerMoves.press accepts only boolean true so a string or number cannot request sprint (TEST ONLY). New in pass 28: press normalizes on with on == true before requested; a truthy non-boolean used to hold sprint on."""

from __future__ import annotations

import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass28Round07Test(unittest.TestCase):
    def test_press_accepts_only_boolean_true(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        start = m.index("local function press(on)")
        end = m.index("_G.HG_sprint = press", start)
        fn = m[start:end]
        self.assertIn("on = on == true", fn)
        self.assertLess(fn.index("on = on == true"), fn.index("requested = on"))

        def press(on, req=False, act=False, burst=0.0):
            on = on is True
            req = on
            if not on:
                act = False
                burst = 0.0
            return req, act, burst

        self.assertEqual((False, False, 0.0), press("yes", True, True, 0.4))
        self.assertEqual((False, False, 0.0), press(1, True, True, 0.4))
        self.assertEqual((False, False, 0.0), press(False, True, True, 0.4))
        self.assertEqual((True, True, 0.4), press(True, True, True, 0.4))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/PlayerMoves.luau").read_bytes(),
            (MAP / "Client/PlayerMoves.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
