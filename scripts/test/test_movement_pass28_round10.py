"""Parkour.canVault rejects explicit non-boolean flat and floorBehind flags while nil keeps the legacy API (TEST ONLY). New in pass 28: only true or nil is accepted; strings, numbers and false used to pass canVault because only false was checked."""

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


class MovementPass28Round10Test(unittest.TestCase):
    def test_can_vault_rejects_nonboolean_flags(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        start = p.index("function Parkour.canVault")
        end = p.index("function Parkour.step", start)
        fn = p[start:end]
        self.assertIn("if obstacle.flat ~= nil and obstacle.flat ~= true then return false end", fn)
        self.assertIn("if obstacle.floorBehind ~= nil and obstacle.floorBehind ~= true then return false end", fn)
        self.assertNotIn("obstacle.flat == false", fn)

        def can_vault(obstacle):
            if not isinstance(obstacle, dict):
                return False
            d = obstacle.get("distance"); h = obstacle.get("height"); clear = obstacle.get("clear") or 0
            if not isinstance(d, (int, float)) or d < 0 or d > 5.0:
                return False
            if not isinstance(h, (int, float)) or h < 2.0 or h > 4.0:
                return False
            if clear < 4.5:
                return False
            if "flat" in obstacle and obstacle["flat"] is not True:
                return False
            if "floorBehind" in obstacle and obstacle["floorBehind"] is not True:
                return False
            return True

        base = {"distance": 2.0, "height": 3.0, "clear": 5.0}
        self.assertTrue(can_vault(base))
        self.assertTrue(can_vault({**base, "flat": True, "floorBehind": True}))
        self.assertFalse(can_vault({**base, "flat": "no"}))
        self.assertFalse(can_vault({**base, "flat": 1}))
        self.assertFalse(can_vault({**base, "floorBehind": "yes"}))
        self.assertFalse(can_vault({**base, "floorBehind": False}))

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
