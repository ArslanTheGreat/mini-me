"""Pass 29 round 16: MineLifeClient.swing refuses a non-number or infinite Health body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass29Round16Test(unittest.TestCase):
    def test_round_16_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function swing()"):code.index("local function patternBeat(dt)")]
        self.assertIn("local liveHealth = hum.Health", fn)
        guard = "if type(liveHealth) ~= \"number\" or liveHealth ~= liveHealth or math.abs(liveHealth) == math.huge then"
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if hum.Sit == true or hum.PlatformStand == true then"))


if __name__ == "__main__":
    unittest.main()
