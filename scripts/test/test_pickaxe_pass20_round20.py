"""Pass 20 round 20: PickaxeJuiceClient hit sounds sanitize CONFIG.soundVolume."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass20Round20Test(unittest.TestCase):
    def test_hit_sounds_sanitize_volume(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        ensure = code[code.index("local function ensureHitSounds(root)"):code.index("local function hitSound()")]
        hit = code[code.index("local function hitSound()"):code.index("local Seams = require(Shared:WaitForChild(\"Seams\"))")]
        guard = 'if type(CONFIG.soundVolume) ~= "number" or CONFIG.soundVolume ~= CONFIG.soundVolume or math.abs(CONFIG.soundVolume) == math.huge or CONFIG.soundVolume < 0 then'
        reset = "CONFIG.soundVolume = 0.18"
        old_ensure = "sound.Volume = CONFIG.soundVolume"
        old_hit = "sound.Volume = CONFIG.soundVolume * Juice.hitStreakVolume(state.hitHeat)"
        for fn, old in ((ensure, old_ensure), (hit, old_hit)):
            self.assertIn(guard, fn)
            self.assertIn(reset, fn)
            self.assertIn(old, fn)
            self.assertLess(fn.index(guard), fn.index(old))
            self.assertLess(fn.index(guard), fn.index(reset))


if __name__ == "__main__":
    unittest.main()
