"""Pass 39 round 18: PickaxeJuiceClient.chips refuses a non-Vector3 origin.

New in pass 39: onImpact validated its origin; the local chips helper still passed a raw at to CFrame.new.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass39Round18Test(unittest.TestCase):
    def test_round_18_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        rest = code[code.index("local function chips(at: Vector3, colour: Color3)"):]
        fn = rest[:rest.find("\nlocal function ", 10)]
        guard = 'if typeof(at) ~= "Vector3" then'
        gate = 'if not Juice.on("chips") then'
        read = "local made = ensurePool()"
        for line in (gate, guard, read):
            self.assertIn(line, fn)
        self.assertLess(fn.index(gate), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
