"""Pass 3 round 9: hit sound pool rebuilds when any pooled sound loses its parent."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass3Round09Test(unittest.TestCase):
    def test_hit_sound_pool_checks_every_slot(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function ensureHitSounds(root)"):code.index("local function hitSound()")]
        self.assertIn("local stale = hitSoundRoot ~= root or #hitSounds == 0", fn)
        self.assertIn("for _, sound in ipairs(hitSounds) do", fn)
        self.assertIn("if not sound.Parent then", fn)
        self.assertIn("stale = true", fn)
        self.assertIn("break", fn)
        self.assertIn("if stale then", fn)
        self.assertNotIn("or not hitSounds[1].Parent", fn)


if __name__ == "__main__":
    unittest.main()
