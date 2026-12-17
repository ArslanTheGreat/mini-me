"""Pass 16 round 16: MineLifeClient.startStrike early refusal clears the click cooldown."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass16Round16Test(unittest.TestCase):
    def test_start_strike_early_refusal_clears_cooldown(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        start = code[code.index("local function startStrike(stage: number)"):code.index("local function swingGap(): number")]
        guard = "if not hum or (type(hum.Health) == \"number\" and not (hum.Health > 0)) or hum.Sit == true or hum.PlatformStand == true then"
        block = start[start.index(guard):start.index("\tstartPatternLoop()")]
        self.assertIn("nextSwingAt = 0", block)
        self.assertLess(block.index("publishPattern(0, \"idle\", false)"), block.index("nextSwingAt = 0"))
        self.assertLess(block.index("nextSwingAt = 0"), block.index("return"))


if __name__ == "__main__":
    unittest.main()
