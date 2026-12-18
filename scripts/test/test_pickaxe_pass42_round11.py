"""Pass 42 round 11: PickaxeJuiceClient.slash refuses a non-Instance CurrentCamera"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass42Round11Test(unittest.TestCase):
    def test_round_11(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function slash(at: Vector3, colour: Color3)'):code.index('local function sparks(at: Vector3, colour: Color3)')]
        guards = ['local camera = workspace.CurrentCamera', 'if camera ~= nil and typeof(camera) ~= "Instance" then', 'camera = nil', 'local look = if camera then camera.CFrame.LookVector else Vector3.new(0, 0, -1)']
        for g in guards:
            self.assertIn(g, fn)
        checks = [('local camera = workspace.CurrentCamera', 'if camera ~= nil and typeof(camera) ~= "Instance" then'), ('if camera ~= nil and typeof(camera) ~= "Instance" then', 'camera = nil'), ('camera = nil', 'local look = if camera then camera.CFrame.LookVector else Vector3.new(0, 0, -1)')]
        for a, b in checks:
            self.assertLess(fn.index(a), fn.index(b), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
