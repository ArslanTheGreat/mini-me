"""Pass 39 round 17: PickaxeJuiceClient.flash refuses a non-Vector3 origin.

New in pass 39: onImpact validated its origin; the local flash helper still passed a raw at to CFrame.new.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass39Round17Test(unittest.TestCase):
    def test_round_17_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function flash(at: Vector3, colour: Color3)"):code.index("local function chips(at: Vector3, colour: Color3)")]
        guard = 'if typeof(at) ~= "Vector3" then'
        gate = 'if not Juice.on("flash") then'
        read = "local rawFlashSeconds = rawget(CONFIG, \"flashSeconds\")"
        for line in (gate, guard, read):
            self.assertIn(line, fn)
        self.assertLess(fn.index(gate), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
