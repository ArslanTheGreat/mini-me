"""Pass 17 round 3: PickaxeClient.tierNow rejects an infinite BETA_Pick."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass17Round03Test(unittest.TestCase):
    def test_tier_now_rejects_infinite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function tierNow(): number"):code.index("local function studs(size: Vector3): string")]
        guard = "if t == math.huge or t == -math.huge then"
        self.assertIn(guard, fn)
        block = fn[fn.index(guard):]
        self.assertIn("return 0", block)
        self.assertLess(fn.index('if type(t) ~= "number" or not (t >= 1) then'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("return math.clamp(math.floor(t), 1, PickaxeTiers.MAX_TIER)"))


if __name__ == "__main__":
    unittest.main()
