"""Pass 14 round 8: PickaxeSwing.playR6 refuses infinite Health."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass14Round08Test(unittest.TestCase):
    def test_play_r6_refuses_infinite_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        play = code[code.index("function PickaxeSwing.playR6(character, kind, onImpact)"):code.index("function PickaxeSwing.play(character, kind, onImpact)")]
        self.assertIn("local liveHealth = hum.Health", play)
        guard = 'if type(liveHealth) == "number" and (liveHealth == math.huge or liveHealth == -math.huge) then'
        self.assertIn(guard, play)
        self.assertLess(play.index("local liveHealth = hum.Health"), play.index(guard))
        self.assertLess(play.index(guard), play.index("if hum.Sit == true or hum.PlatformStand == true then"))


if __name__ == "__main__":
    unittest.main()
