"""Pass 42 round 16: ToolInput.showSpyglass refuses a non-Instance fallback camera"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass42Round16Test(unittest.TestCase):
    def test_round_16(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/ToolInput.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function showSpyglass(onNow: boolean)'):code.index('local function restoreShield()')]
        # Pass 44 round 12 (source commit 15154081): the stored FOV is checked into base and restored from base.
        guards = ['local cam = spyglassCamera or camera or workspace.CurrentCamera', 'if cam ~= nil and typeof(cam) ~= "Instance" then', 'cam = nil', 'local base = spyglassBase', 'cam.FieldOfView = base']
        for g in guards:
            self.assertIn(g, fn)
        checks = [('local cam = spyglassCamera or camera or workspace.CurrentCamera', 'if cam ~= nil and typeof(cam) ~= "Instance" then'), ('if cam ~= nil and typeof(cam) ~= "Instance" then', 'cam = nil'), ('cam = nil', 'local base = spyglassBase'), ('local base = spyglassBase', 'cam.FieldOfView = base')]
        for a, b in checks:
            self.assertLess(fn.index(a), fn.index(b), "guard must come before the read")


if __name__ == "__main__":
    unittest.main()
