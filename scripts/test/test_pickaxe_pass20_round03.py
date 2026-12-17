"""Pass 20 round 3: ToolUse bandage job sanitizes Health and MaxHealth before healing."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass20Round03Test(unittest.TestCase):
    def test_bandage_sanitizes_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        fn = code[code.index("bandage = function(player, _tool)"):code.index("pickaxe = function(player, _tool)")]
        hp = "local hp = tonumber(hum.Health)"
        hpguard = "if not hp or hp ~= hp or math.abs(hp) == math.huge then"
        dead = "if hp <= 0 then"
        maxhp = "local maxHealth = tonumber(hum.MaxHealth)"
        maxguard = "if not maxHealth or maxHealth ~= maxHealth or maxHealth <= 0 or math.abs(maxHealth) == math.huge then"
        heal = "hum.Health = math.min(maxHealth, hp + 25)"
        for line in (hp, hpguard, dead, maxhp, maxguard, heal):
            self.assertIn(line, fn)
        self.assertNotIn("if hum.Health <= 0 then", fn)
        self.assertLess(fn.index(hp), fn.index(hpguard))
        self.assertLess(fn.index(hpguard), fn.index(dead))
        self.assertLess(fn.index(dead), fn.index(maxhp))
        self.assertLess(fn.index(maxguard), fn.index(heal))


if __name__ == "__main__":
    unittest.main()
