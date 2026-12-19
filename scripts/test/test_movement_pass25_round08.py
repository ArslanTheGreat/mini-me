"""Movement audit pass 25 round 08: MoveFeel.forgetCharacter clears published arm attributes (TEST ONLY).

New in pass 25: when the sprint arm writer drops a character on death, seat, PlatformStand or
swap, it now writes zero to the five HG_RunArms attributes before it forgets the character, so
a dead rig no longer reads stale sprint arms.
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


class MovementPass25Round08Test(unittest.TestCase):
    def test_forget_character_zeroes_arm_attributes(self) -> None:
        f = code(SRC / "client" / "MoveFeel.luau")
        start = f.index("local function forgetCharacter")
        end = f.index("clear(player.Character)", start)
        fn = f[start:end]
        for attr in ("HG_RunArmsWeight", "HG_RunArmsClipLeft", "HG_RunArmsClipRight", "HG_RunArmsExtraLeft", "HG_RunArmsExtraRight"):
            line = f'armState.character:SetAttribute("{attr}", 0)'
            self.assertIn(line, fn)
        self.assertLess(fn.index('armState.character:SetAttribute("HG_RunArmsWeight", 0)'), fn.index("armState.character = nil"))

        def forget(attrs):
            out = dict(attrs)
            for key in ("HG_RunArmsWeight", "HG_RunArmsClipLeft", "HG_RunArmsClipRight", "HG_RunArmsExtraLeft", "HG_RunArmsExtraRight"):
                out[key] = 0
            return out, None

        attrs, char = forget({"HG_RunArmsWeight": 1.0, "HG_RunArmsExtraLeft": 12.5})
        self.assertEqual(0, attrs["HG_RunArmsWeight"])
        self.assertEqual(0, attrs["HG_RunArmsExtraLeft"])
        self.assertIsNone(char)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "MoveFeel.luau").read_bytes(),
            (MAP / "Client" / "MoveFeel.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
