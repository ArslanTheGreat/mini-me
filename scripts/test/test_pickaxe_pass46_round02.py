"""Pass 46 round 2: MineLifeClient.publishPattern refuses a non-number or non-finite stage."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass45Round02Test(unittest.TestCase):
    def test_round_02(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function publishPattern(stage: number, phase: string, buffered: boolean)"):code.index('print("[Swing] pattern: "')]
        guard = 'if type(stage) ~= "number" or stage ~= stage or math.abs(stage) == math.huge then'
        read = "local row = if stage > 0 then PickaxeClip.strike(stage) else nil"
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("stage = 0", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
