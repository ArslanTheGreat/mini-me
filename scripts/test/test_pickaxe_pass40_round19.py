"""Pass 40 round 19: PickaxeJuiceClient.onImpact clears a non-Instance seam.

New in pass 40: pass 40 round 18 guarded state.character in impactFrameFlash; onImpact still called GetAttribute on a seam from seamNear that is not an Instance.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass40Round19Test(unittest.TestCase):
    def test_round_19_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local seam = seamNear(at)'):code.index('local function bindTool(tool)')]
        self.assertIn('local seam = seamNear(at)', fn)
        self.assertIn('if seam ~= nil and typeof(seam) ~= "Instance" then', fn)
        self.assertIn('seam = nil', fn)
        self.assertIn('local hits = seam and seam:GetAttribute("MineStr")', fn)
        self.assertLess(fn.index('local seam = seamNear(at)'), fn.index('if seam ~= nil and typeof(seam) ~= "Instance" then'))
        self.assertLess(fn.index('if seam ~= nil and typeof(seam) ~= "Instance" then'), fn.index('seam = nil'))
        self.assertLess(fn.index('seam = nil'), fn.index('local hits = seam and seam:GetAttribute("MineStr")'))


if __name__ == "__main__":
    unittest.main()
