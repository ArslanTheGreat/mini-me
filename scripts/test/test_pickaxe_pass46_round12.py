"""Pass 46 round 12: PhysicalMining.toolOf refuses a non-Instance player."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass45Round12Test(unittest.TestCase):
    def test_round_12(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function toolOf(player: Player)"):code.index("local function voiceHost(seam: Instance?): Instance?")]
        guard = 'if typeof(player) ~= "Instance" then'
        read = 'pick = player:GetAttribute("BETA_Pick")'
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return TOOL[1], 1", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
