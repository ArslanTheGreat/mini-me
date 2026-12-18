"""Pass 52 round 19: PickaxeClient.fit refuses a non-Vector3 fit result."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass52Round19Test(unittest.TestCase):
    def test_round_19(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function fit(tool)"):code.index("local KNOWN =")]
        call = "local after = Pickaxe.fit(tool)"
        guard = 'if typeof(after) ~= "Vector3" then'
        use = "if not fitDone[tool] then"
        for s in (call, guard, use):
            self.assertIn(s, fn)
        self.assertLess(fn.index(call), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(use))
        self.assertIn("tool.Name, studs(after), math.max(after.X, after.Y, after.Z)", fn)


if __name__ == "__main__":
    unittest.main()
