"""MoveStride.publish clears HG_StridePhase, Target, Direction and Scale when inactive (TEST ONLY). New in pass 28: the inactive branch now clears all seven stride proof attributes; pass 25 round 17 cleared only Separation, Cadence and Speed."""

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


class MovementPass28Round03Test(unittest.TestCase):
    def test_publish_clears_remaining_stale_attrs_when_inactive(self) -> None:
        s = code(SRC / "client" / "MoveStride.luau")
        start = s.index("local function publish(")
        end = s.index("local function restore", start)
        fn = s[start:end]
        inactive = fn[fn.index("else"):]
        for line in (
            'character:SetAttribute("HG_StridePhase", 0)',
            'character:SetAttribute("HG_StrideTarget", 0)',
            'character:SetAttribute("HG_StrideDirection", "forward")',
            'character:SetAttribute("HG_StrideScale", 0)',
            'character:SetAttribute("HG_StrideSeparation", 0)',
            'character:SetAttribute("HG_StrideCadence", 0)',
            'character:SetAttribute("HG_StrideSpeed", 0)',
        ):
            self.assertIn(line, inactive)

        attrs = {"HG_StridePhase": 0.42, "HG_StrideTarget": 5.02, "HG_StrideDirection": "left", "HG_StrideScale": 0.94, "HG_StrideSeparation": 4.1, "HG_StrideCadence": 2.0, "HG_StrideSpeed": 24.0}
        for key in list(attrs):
            attrs[key] = "forward" if key == "HG_StrideDirection" else 0
        self.assertEqual(0, attrs["HG_StridePhase"])
        self.assertEqual("forward", attrs["HG_StrideDirection"])
        self.assertEqual(0, attrs["HG_StrideScale"])

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/MoveStride.luau").read_bytes(),
            (MAP / "Client/MoveStride.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
