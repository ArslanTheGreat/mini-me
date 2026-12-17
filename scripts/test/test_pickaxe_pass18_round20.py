"""Pass 18 round 20: PickaxeJuiceClient.shake stops on a non-number Health body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass18Round20Test(unittest.TestCase):
    def test_shake_stops_on_non_number_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function shake(heavy: boolean)"):code.index("local function flash(at: Vector3, colour: Color3)")]
        old = 'if type(shakeHealth) == "number" and (shakeHealth == math.huge or shakeHealth == -math.huge) then'
        guard = 'if type(shakeHealth) ~= "number" then'
        state_check = "if state.shakeToken ~= token or not humanoid.Parent"
        self.assertIn("local shakeHealth = humanoid.Health", fn)
        self.assertIn(old, fn)
        self.assertIn(guard, fn)
        self.assertLess(fn.index(old), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(state_check))
        block = fn[fn.index(guard):fn.index(state_check)]
        self.assertIn("break", block)


if __name__ == "__main__":
    unittest.main()
