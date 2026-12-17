"""Pass 20 round 14: PickaxeSwing.playR6 refuses a non-number Humanoid Health before the compare."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass20Round14Test(unittest.TestCase):
    def test_play_r6_guards_non_number_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        play = code[code.index("function PickaxeSwing.playR6(character, kind, onImpact)"):code.index("function PickaxeSwing.play(character, kind, onImpact)")]
        read = "local humHealth = hum and tonumber(hum.Health)"
        guard = "if hum and (not humHealth or humHealth ~= humHealth or not (humHealth > 0) or math.abs(humHealth) == math.huge) then"
        old = "if not hum or hum.Health <= 0 then"
        self.assertIn(read, play)
        self.assertIn(guard, play)
        self.assertIn(old, play)
        self.assertLess(play.index(read), play.index(guard))
        self.assertLess(play.index(guard), play.index(old))
        block = play[play.index(guard):play.index(old)]
        self.assertIn("return 0", block)


if __name__ == "__main__":
    unittest.main()
