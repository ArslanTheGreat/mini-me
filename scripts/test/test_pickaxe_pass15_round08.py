"""Pass 15 round 8: PickaxeSwing.PreSimulation releases a swing when infinite Health appears mid-swing."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round08Test(unittest.TestCase):
    def test_pre_simulation_releases_infinite_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("RunService.PreSimulation:Connect"):code.index("function PickaxeSwing.stop(character)")]
        guard = 'if hum and type(hum.Health) == "number" and (hum.Health == math.huge or hum.Health == -math.huge) then'
        self.assertIn(guard, fn)
        block = fn[fn.index(guard):fn.index("continue", fn.index(guard))]
        for expected in ("PickaxeSwing.release(character)", "active[character] = nil"):
            self.assertIn(expected, block)
        self.assertLess(fn.index('if hum and type(hum.Health) == "number" and hum.Health <= 0 then'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index('if hum and type(hum.Health) == "number" and not (hum.Health > 0) then'))
        self.assertLess(fn.index(guard), fn.index("if hum.Sit == true or hum.PlatformStand == true then"))


if __name__ == "__main__":
    unittest.main()
