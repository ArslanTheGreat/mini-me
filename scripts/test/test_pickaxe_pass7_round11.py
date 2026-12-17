"""Pass 7 round 11: MineAir.hit and settle stop a pooled slot before replaying it."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass7Round11Test(unittest.TestCase):
    def test_mine_air_pooled_sounds_stop_before_replay(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineAir.luau").read_text(encoding="utf-8"))
        hit = code[code.index("function MineAir.hit(at: Vector3, tier: string?, tint: Color3?)"):code.index("function MineAir.settle(at: Vector3, tint: Color3?)")]
        settle = code[code.index("function MineAir.settle(at: Vector3, tint: Color3?)"):code.index("function MineAir.hum(core: BasePart, tier: string?, _tint: Color3?)")]
        for fn in (hit, settle):
            self.assertIn("slot.sound:Stop()", fn)
            self.assertIn("slot.sound.TimePosition = 0", fn)
            self.assertLess(fn.index("slot.sound:Stop()"), fn.index("slot.sound.TimePosition = 0"))
            self.assertLess(fn.index("slot.sound.TimePosition = 0"), fn.index("slot.sound:Play()"))


if __name__ == "__main__":
    unittest.main()
