"""Pass 46 round 10: PhysicalMining.voiceHost refuses a non-Instance seam."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass45Round10Test(unittest.TestCase):
    def test_round_10(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function voiceHost(seam: Instance?): Instance?"):code.index("local function sound(parent: Instance, world: Vector3, kind: string)")]
        guard = 'if seam ~= nil and typeof(seam) ~= "Instance" then'
        read = 'if seam and seam:IsA("Model") then'
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return nil", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
