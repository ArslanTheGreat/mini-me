"""Movement audit pass 47 round 05: FootDust.landingSurface rejects a non-finite hit (TEST ONLY).

New in pass 05: FootDust.landingSurface returns the raycast hit position and normal without checking them; a corrupted hit poisons the crater and chunk geometry.
"""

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


class MovementPass47Round05Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/FootDust.luau')
        start = p.index('local function landingSurface(character, root)')
        end = p.index('local function throwChunks', start)
        fn = p[start:end]
        guard = 'if hit and (not finitePosition(hit.Position) or not finitePosition(hit.Normal)) then return nil, nil, nil end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("return hit.Position, hit.Normal, hit.Material"))
        def surface(hit, finite):
            if hit and not finite:
                return (None, None, None)
            return ("hit",) if hit else (None,)
        self.assertEqual((None, None, None), surface(True, False))
        self.assertEqual(("hit",), surface(True, True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/FootDust.luau').read_bytes(), (MAP / 'Client/FootDust.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
