"""Pass 7 round 10: PickaxeJuiceClient.hitSound stops a pooled tick before replaying it."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass7Round10Test(unittest.TestCase):
    def test_hit_sound_stops_before_replay(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function hitSound()"):code.index("local function onCorePop")]
        self.assertIn("sound:Stop()", fn)
        self.assertIn("sound.TimePosition = 0", fn)
        self.assertIn("sound:Play()", fn)
        self.assertLess(fn.index("sound:Stop()"), fn.index("sound.TimePosition = 0"))
        self.assertLess(fn.index("sound.TimePosition = 0"), fn.index("sound:Play()"))


if __name__ == "__main__":
    unittest.main()
