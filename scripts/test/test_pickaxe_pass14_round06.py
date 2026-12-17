"""Pass 14 round 6: PickaxeSwing releases a swing when Health stops being a number."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass14Round06Test(unittest.TestCase):
    def test_presim_releases_non_number_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        loop = code[code.index("RunService.PreSimulation:Connect(function(dt)"):code.index("function PickaxeSwing.stop(character)")]
        guard = 'if hum and type(hum.Health) ~= "number" then'
        old = 'if hum and type(hum.Health) == "number" and hum.Health <= 0 then'
        self.assertIn(guard, loop)
        self.assertIn("PickaxeSwing.release(character)", loop[loop.index(guard):])
        self.assertIn("active[character] = nil", loop[loop.index(guard):])
        self.assertLess(loop.index(guard), loop.index(old))
        self.assertLess(loop.index(guard), loop.index("local step = tonumber(dt)"))


if __name__ == "__main__":
    unittest.main()
