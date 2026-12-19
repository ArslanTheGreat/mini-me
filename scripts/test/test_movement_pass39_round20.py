"""PlayerMoves.writeStamina publishes only boolean exhausted and sprinting values. New in pass 39: pass 26 guarded value and seconds, pass 27 and 31 guarded SprintStamina stored flags, not the PlayerMoves attribute publish. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass39Round20Test(unittest.TestCase):

    def test_write_stamina_publishes_boolean_flags(self) -> None:
        s = code(SRC / "client/PlayerMoves.luau")
        fn = s[s.index("local function writeStamina()"):s.index("local function writeAttributes")]
        self.assertIn("local exhausted = stamina.exhausted == true", fn)
        self.assertIn("local sprinting = stamina.sprinting == true", fn)
        self.assertIn('player:SetAttribute("HG_StaminaExhausted", exhausted)', fn)
        self.assertIn('player:SetAttribute("HG_StaminaSprinting", sprinting)', fn)
        self.assertLess(fn.index("local exhausted = stamina.exhausted == true"), fn.index('player:SetAttribute("HG_StaminaExhausted"'))
        def flag(v):
            return v is True
        self.assertFalse(flag("yes"))
        self.assertFalse(flag(1))
        self.assertTrue(flag(True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/PlayerMoves.luau").read_bytes(), (MAP / "Client/PlayerMoves.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
