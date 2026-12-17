"""Pass 3 round 4: death and respawn stop the pooled hit sounds."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass3Round04Test(unittest.TestCase):
    def test_clear_look_stops_pooled_hit_sounds(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        clear = code[code.index("local function clearLook()"):code.index("local function profileNow()")]
        self.assertIn("local stopHitSounds = function() end", code)
        self.assertIn("stopHitSounds()", clear)
        stop = code[code.index("stopHitSounds = function()"):code.index("local function ensureHitSounds(root)")]
        self.assertIn("for _, sound in ipairs(hitSounds) do", stop)
        self.assertIn("sound:Stop()", stop)
        self.assertIn("hitSounds = {}", stop)
        self.assertIn("hitSoundRoot = nil", stop)
        self.assertIn("hitSoundIndex = 0", stop)


if __name__ == "__main__":
    unittest.main()
