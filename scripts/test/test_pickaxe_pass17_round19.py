"""Pass 17 round 19: PickaxeJuiceClient.shake stops on an infinite Health body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass17Round19Test(unittest.TestCase):
    def test_shake_stops_on_infinite_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function shake(heavy: boolean)"):code.index("local function flash(at: Vector3, colour: Color3)")]
        guard = 'if type(shakeHealth) == "number" and (shakeHealth == math.huge or shakeHealth == -math.huge) then'
        old = "if state.shakeToken ~= token or not humanoid.Parent"
        self.assertIn("local shakeHealth = humanoid.Health", fn)
        self.assertIn(guard, fn)
        self.assertIn(old, fn)
        self.assertLess(fn.index("local shakeHealth = humanoid.Health"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(old))
        block = fn[fn.index(guard):]
        self.assertIn("break", block[:block.index(old)])


if __name__ == "__main__":
    unittest.main()
