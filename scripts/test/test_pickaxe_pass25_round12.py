"""Pass 25 round 12: MineLife.ownedGirl refuses a non-table DeepWell state."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass25Round12Test(unittest.TestCase):
    def test_round_12_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function ownedGirl(player: Player): Model?"):code.index("local function sendAssist(player: Player, at: Vector3, tier: string)")]
        state = 'local state = DeepWell.state(player)'
        guard = 'if type(state) ~= "table" or type(state.collection) ~= "table" then'
        folder = 'local folder = workspace:FindFirstChild("DeepWellGirls")'
        for line in (state, guard, folder):
            self.assertIn(line, fn)
        self.assertLess(fn.index(state), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(folder))
        self.assertIn("return nil", fn[fn.index(guard):fn.index(folder)])


if __name__ == "__main__":
    unittest.main()
