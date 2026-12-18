"""Pass 36 round 18: ToolInput.showSpyglass refuses a non-Instance CurrentCamera"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round18Test(unittest.TestCase):
    def test_round_18_spyglass_camera(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/ToolInput.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function showSpyglass(onNow: boolean)"):code.index("local function restoreShield()")]
        guard = 'if typeof(camera) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertIn("camera = nil", fn[fn.index(guard):])
        self.assertLess(fn.index("local camera = workspace.CurrentCamera"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("if onNow and camera then"))
        self.assertLess(fn.index(guard), fn.index("camera.FieldOfView"))


if __name__ == "__main__":
    unittest.main()
