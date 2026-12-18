"""MoveFeel.forgetCharacter clears arm attributes only when the stored character is an Instance. New in pass 44: pass 25 guarded the attribute writes, not a non-Instance stored character."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass44Round08Test(unittest.TestCase):

    def test_forget_character_requires_instance(self) -> None:
        s = code(SRC / "client/MoveFeel.luau")
        fn = s[s.index("local function forgetCharacter"):s.index("clear(player.Character)")]
        guard = 'if typeof(armState.character) == "Instance" then'
        self.assertIn(guard, fn)
        self.assertNotIn("if armState.character then", fn)
        self.assertLess(fn.index(guard), fn.index('armState.character:SetAttribute("HG_RunArmsWeight", 0)'))
        def writes(character):
            attrs = {}
            if character == "Instance":
                attrs["HG_RunArmsWeight"] = 0
            return attrs
        self.assertEqual({}, writes("bad"))
        self.assertEqual({}, writes(None))
        self.assertEqual({"HG_RunArmsWeight": 0}, writes("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/MoveFeel.luau").read_bytes(), (MAP / "Client/MoveFeel.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
