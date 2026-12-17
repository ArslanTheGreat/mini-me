"""Pass 17 round 20: PickaxeJuiceClient.onCorePop ignores a NaN or infinite drop point."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass17Round20Test(unittest.TestCase):
    def test_core_pop_rejects_non_finite_point(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        pop = code[code.index("local function onCorePop(at, _rank)"):code.index("local remotes = ReplicatedStorage")]
        typeof = 'if typeof(at) ~= "Vector3" then'
        guard = "if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z"
        key = 'local pendingKey = tostring(at.X) .. "," .. tostring(at.Y) .. "," .. tostring(at.Z)'
        self.assertIn(typeof, pop)
        self.assertIn(guard, pop)
        self.assertIn(key, pop)
        self.assertLess(pop.index(typeof), pop.index(guard))
        self.assertLess(pop.index(guard), pop.index(key))
        block = pop[pop.index(guard):pop.index(key)]
        for needle in ("at.X == math.huge", "at.Y == math.huge", "at.Z == math.huge", "return"):
            self.assertIn(needle, block)


if __name__ == "__main__":
    unittest.main()
