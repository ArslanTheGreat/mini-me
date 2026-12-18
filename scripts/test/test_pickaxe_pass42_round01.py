"""Pass 42 round 1: MineLifeClient.startStrike refuses a non-Instance CurrentCamera.

New in pass 42: pass 40 rounds 2 and 3 guarded screenWidth, bindHintCamera and cameraReport;
startStrike still read CFrame.LookVector on a non-Instance workspace.CurrentCamera.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass42Round01Test(unittest.TestCase):
    def test_round_01_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function startStrike(stage: number)"):code.index("local function swingGap(): number")]
        read = "local camera = workspace.CurrentCamera"
        guard = 'if camera ~= nil and typeof(camera) ~= "Instance" then'
        reset = "camera = nil"
        use = "local rawAim = if camera then camera.CFrame.LookVector else Vector3.new(0, 0, -1)"
        for line in (read, guard, reset, use):
            self.assertIn(line, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(use))


if __name__ == "__main__":
    unittest.main()
