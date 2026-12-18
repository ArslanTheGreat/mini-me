"""Movement audit pass 25 round 17: MoveStride.publish clears stale stride proof attributes (TEST ONLY).

New in pass 25: when the ground-locked stride writer goes inactive on stand, death, air, stance
or a teleport, it now writes HG_StrideSeparation, HG_StrideCadence and HG_StrideSpeed back to 0
instead of leaving the last moving values on the character.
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


class MovementPass25Round17Test(unittest.TestCase):
    def test_publish_clears_stale_attributes_when_inactive(self) -> None:
        s = code(SRC / "client" / "MoveStride.luau")
        start = s.index("local function publish(")
        end = s.index("local function restore(", start)
        fn = s[start:end]
        for line in (
            'character:SetAttribute("HG_StrideSeparation", 0)',
            'character:SetAttribute("HG_StrideCadence", 0)',
            'character:SetAttribute("HG_StrideSpeed", 0)',
        ):
            self.assertIn(line, fn)
            self.assertLess(fn.index("if active then"), fn.index(line))
        self.assertIn("else\n\t\tcharacter:SetAttribute(\"HG_StrideSeparation\", 0)", fn)

        def publish(active, attrs, sep=0.0, cad=0.0, speed=0.0):
            out = dict(attrs)
            out["HG_StrideActive"] = active
            if active:
                out["HG_StrideSeparation"] = round(sep, 2)
                out["HG_StrideCadence"] = round(cad, 2)
                out["HG_StrideSpeed"] = round(speed, 1)
            else:
                out["HG_StrideSeparation"] = 0
                out["HG_StrideCadence"] = 0
                out["HG_StrideSpeed"] = 0
            return out

        moving = publish(True, {}, 2.04, 4.41, 18.0)
        self.assertEqual(2.04, moving["HG_StrideSeparation"])
        stopped = publish(False, moving)
        self.assertEqual(0, stopped["HG_StrideSeparation"])
        self.assertEqual(0, stopped["HG_StrideCadence"])
        self.assertEqual(0, stopped["HG_StrideSpeed"])

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "MoveStride.luau").read_bytes(),
            (MAP / "Client" / "MoveStride.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
