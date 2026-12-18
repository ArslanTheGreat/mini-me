"""Pass 33 round 9: MineLife.ownedGirl ignores a non-number collection count.

New in pass 33: pass 25 round 12 checked the state and collection are tables; a string or table count still errored on the > compare."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass33Round09Test(unittest.TestCase):
    def test_round_09_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function ownedGirl(player: Player): Model?"):code.index("local function sendAssist")]
        self.assertIn("local owned = state.collection[id]", fn)
        self.assertIn('if type(owned) == "number" and owned == owned and owned > 0 then', fn)
        self.assertNotIn("(state.collection[id] or 0) > 0", fn)


if __name__ == "__main__":
    unittest.main()
