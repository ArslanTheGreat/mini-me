"""Pass 17 round 18: PickaxeJuiceClient.onImpact ignores a non-number or infinite Health body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass17Round18Test(unittest.TestCase):
    def test_impact_rejects_invalid_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function onImpact(at, _tier, hitColour, breaking)"):code.index("local function bindTool(tool)")]
        old = "if not character or player.Character ~= character or not humanoid or humanoid.Health <= 0 then"
        guard = 'if humanoid and (type(humanoid.Health) ~= "number" or humanoid.Health ~= humanoid.Health or math.abs(humanoid.Health) == math.huge) then'
        self.assertIn(old, fn)
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index(old))
        block = fn[fn.index(guard):fn.index(old)]
        self.assertIn("return", block)
        self.assertIn('if type(humanoid.Health) == "number" and not (humanoid.Health > 0) then', fn[fn.index(old):])


if __name__ == "__main__":
    unittest.main()
