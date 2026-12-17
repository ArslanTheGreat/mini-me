"""Pass 21 round 12: PickaxeJuiceClient hit sounds sanitize CONFIG.soundId."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass21Round12Test(unittest.TestCase):
    def test_hit_sound_id_finite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        helper = "local function soundIdNow(): string"
        read = "if type(id) ~= \"string\" or id == \"\" then"
        fallback = 'return "rbxassetid://6895079853"'
        for line in (helper, read, fallback):
            self.assertIn(line, code)
        self.assertLess(code.index(helper), code.index("local function ensureHitSounds(root)"))
        ensure = code[code.index("local function ensureHitSounds(root)"):code.index("local function hitSound()")]
        hit = code[code.index("local function hitSound()"):code.index("local function seamNear(at: Vector3)")]
        self.assertIn("sound.SoundId = soundIdNow()", ensure)
        self.assertIn("sound.SoundId = soundIdNow()", hit)
        self.assertNotIn("sound.SoundId = CONFIG.soundId", ensure)
        self.assertNotIn("sound.SoundId = CONFIG.soundId", hit)

if __name__ == "__main__":
    unittest.main()
