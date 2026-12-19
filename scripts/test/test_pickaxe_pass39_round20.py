"""Pass 39 round 20: PickaxeJuiceClient.shake refuses a non-Instance character.

New in pass 39: pass 34 guarded onImpact state.character; the local shake helper still walked a non-Instance character for its Humanoid.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass39Round20Test(unittest.TestCase):
    def test_round_20_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function shake(heavy: boolean)"):code.index("local function flash(at: Vector3, colour: Color3)")]
        read = "local character = state.character"
        guard = 'if character and typeof(character) ~= "Instance" then'
        reset = "character = nil"
        use = 'local humanoid = character and character:FindFirstChildOfClass("Humanoid")'
        for line in (read, guard, reset, use):
            self.assertIn(line, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(use))


if __name__ == "__main__":
    unittest.main()
