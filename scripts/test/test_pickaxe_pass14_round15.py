"""Pass 14 round 15: PickaxeSwing and MineLifeClient refuse a hidden pickaxe Handle."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass14Round15Test(unittest.TestCase):
    def test_hidden_handle_refused_by_swing_and_mining(self) -> None:
        root = ROOT / "projects/hidden-gems-beta/src"
        swing = code_only((root / "shared" / "PickaxeSwing.luau").read_text(encoding="utf-8"))
        mine = code_only((root / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        tool_of = swing[swing.index("local function toolOf(character)"):swing.index("local function shakeOn(character)")]
        tool_on = mine[mine.index("local function toolOnCharacter(): Instance?"):mine.index("local function reachNow(): number")]
        guard = "if (handle.Transparency or 0) < 1 and (handle.LocalTransparencyModifier or 0) < 1 then"
        for fn, ret in ((tool_of, "return child, handle"), (tool_on, "return child")):
            self.assertIn(guard, fn)
            self.assertLess(fn.index(guard), fn.index(ret, fn.index(guard)))


if __name__ == "__main__":
    unittest.main()
