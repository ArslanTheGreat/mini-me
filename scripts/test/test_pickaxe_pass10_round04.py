"""Pass 10 round 4: PickaxeSwing cancels a swing when the body sits or ragdolls mid-swing."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass10Round04Test(unittest.TestCase):
    def test_presim_cancels_on_seated_or_ragdolled(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        loop = code[code.index("RunService.PreSimulation:Connect(function(dt)"):code.index("function PickaxeSwing.stop(character)")]
        guard = "if hum.Sit == true or hum.PlatformStand == true then"
        self.assertIn(guard, loop)
        self.assertIn("PickaxeSwing.release(character)", loop)
        self.assertLess(loop.index(guard), loop.index("PickaxeSwing.release(character)", loop.index(guard)))
        self.assertLess(loop.index(guard), loop.index("local step = tonumber(dt)"))
        self.assertNotIn("state.elapsed += step", loop[loop.index(guard):loop.index("local step = tonumber(dt)")])


if __name__ == "__main__":
    unittest.main()
