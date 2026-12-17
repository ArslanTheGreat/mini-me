"""Pass 18 round 18: ToolOwn.handBack refuses a non-finite or non-number Health body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass18Round18Test(unittest.TestCase):
    def test_handback_rejects_invalid_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        handback = code[code.index("local function handBack(player, char)"):code.index("local function hook(player)")]
        old = 'if type(hum.Health) == "number" and not (hum.Health > 0) then'
        guard = 'if type(hum.Health) ~= "number" or hum.Health == math.huge or hum.Health == -math.huge then'
        sync = "ToolOwn.sync(player)"
        self.assertIn(old, handback)
        self.assertIn(guard, handback)
        self.assertLess(handback.index(old), handback.index(guard))
        self.assertLess(handback.index(guard), handback.index(sync))
        block = handback[handback.index(guard):handback.index(sync)]
        self.assertIn("return", block)


if __name__ == "__main__":
    unittest.main()
