"""Pass 40 round 1: MineLifeClient.bindHintCamera refuses a non-Instance CurrentCamera.

New in pass 40: pass 36 round 2 guarded PickaxeJuiceClient banner camera reads; MineLifeClient's hint camera still read GetPropertyChangedSignal on a non-Instance CurrentCamera.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass40Round01Test(unittest.TestCase):
    def test_round_01_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function bindHintCamera()"):code.index("bindHintCamera()\nworkspace:GetPropertyChangedSignal")]
        read = "local camera = workspace.CurrentCamera"
        guard = 'if camera ~= nil and typeof(camera) ~= "Instance" then'
        reset = "camera = nil"
        use = 'hintCameraConn = camera:GetPropertyChangedSignal("ViewportSize"):Connect(function()'
        for line in (read, guard, reset, use):
            self.assertIn(line, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(use))


if __name__ == "__main__":
    unittest.main()
