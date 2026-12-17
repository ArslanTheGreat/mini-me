"""Pass 20 round 15: PickaxeSwing PreSimulation releases a swing on a non-number or infinite Health."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass20Round15Test(unittest.TestCase):
    def test_pre_simulation_guards_non_number_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("RunService.PreSimulation:Connect"):code.index("function PickaxeSwing.stop(character)")]
        guard = 'if hum and (type(hum.Health) ~= "number" or hum.Health ~= hum.Health or math.abs(hum.Health) == math.huge) then'
        self.assertIn(guard, fn)
        block = fn[fn.index(guard):fn.index("continue", fn.index(guard))]
        self.assertIn("PickaxeSwing.release(character)", block)
        self.assertIn("active[character] = nil", block)
        self.assertLess(fn.index(guard), fn.index('if hum and type(hum.Health) == "number" and hum.Health <= 0 then'))
        self.assertLess(fn.index('if hum and type(hum.Health) == "number" and hum.Health <= 0 then'), fn.index('if hum and type(hum.Health) == "number" and not (hum.Health > 0) then'))


if __name__ == "__main__":
    unittest.main()
