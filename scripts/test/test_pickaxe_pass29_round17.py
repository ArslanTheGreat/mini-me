"""Pass 29 round 17: MineLifeClient.startStrike contact refuses non-number or infinite Health."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass29Round17Test(unittest.TestCase):
    def test_round_17_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function startStrike(stage: number)"):code.index("local function swingGap()")]
        guard = "if type(liveHum.Health) ~= \"number\" or math.abs(liveHum.Health) == math.huge then"
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if liveHum.Sit == true or liveHum.PlatformStand == true then"))


if __name__ == "__main__":
    unittest.main()
