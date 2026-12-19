"""Pass 27 round 15: MineLifeClient.startStrike refuses a non-number Health body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass27Round15Test(unittest.TestCase):
    def test_start_strike_refuses_non_number_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function startStrike(stage: number)"):code.index("startPatternLoop()")]
        dead = "if not hum or (type(hum.Health) == \"number\" and not (hum.Health > 0)) or hum.Sit == true or hum.PlatformStand == true then"
        guard = 'if hum and type(hum.Health) ~= "number" then'
        inf_guard = 'if hum and type(hum.Health) == "number" and math.abs(hum.Health) == math.huge then'
        for line in (dead, guard, inf_guard):
            self.assertIn(line, fn)
        self.assertLess(fn.index(dead), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(inf_guard))
        part = fn[fn.index(guard):fn.index(inf_guard)]
        self.assertIn("PickaxeClip.patternReset(pattern)", part)
        self.assertIn("stopPatternLoop()", part)
        self.assertIn('publishPattern(0, "idle", false)', part)
        self.assertIn("return", part)


if __name__ == "__main__":
    unittest.main()
