"""Pass 20 round 11: PickaxeJuiceClient.chips sanitizes chipSeconds."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass20Round11Test(unittest.TestCase):
    def test_chips_sanitizes_seconds(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function chips(at: Vector3, colour: Color3)"):code.index("local hitSoundRoot = nil")]
        sec = "local chipSeconds = tonumber(CONFIG.chipSeconds) or 0.5"
        guard = "if chipSeconds ~= chipSeconds or chipSeconds <= 0 or math.abs(chipSeconds) == math.huge then"
        reset = "chipSeconds = 0.5"
        tween = "TweenInfo.new(chipSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out)"
        delay = "task.delay(chipSeconds + 0.05, function()"
        for line in (sec, guard, reset, tween, delay):
            self.assertIn(line, fn)
        self.assertLess(fn.index(sec), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(tween))
        self.assertNotIn("TweenInfo.new(CONFIG.chipSeconds", fn)
        self.assertNotIn("task.delay(CONFIG.chipSeconds", fn)


if __name__ == "__main__":
    unittest.main()
