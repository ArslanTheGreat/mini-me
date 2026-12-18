"""Pickaxe feel pass 62 round 01: separate break dust pool (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JUICE_MAP = ROOT / "projects/hidden-gems/Shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
CLIENT_MAP = ROOT / "projects/hidden-gems/Client/PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass62Round01Test(unittest.TestCase):
    def test_round_01_separate_break_dust_pool(self) -> None:
        c = code(CLIENT)
        pool = c[c.index("local function ensurePool"):c.index("\nensurePool()")]
        for s in (
            'puff.Name = "HG_BreakDust"',
            'for _ = 1, poolCount(CONFIG.breakDustCount, 4, 8) do',
            'puff.Size = Vector3.new(0.30, 0.30, 0.30)',
            'table.insert(made.breakDust, { part = puff, token = 0, tween = nil })',
        ):
            self.assertIn(s, pool)
        self.assertIn("breakDust = {}", c[c.index("local made = { folder = folder"):c.index("local ball = Instance.new")])
        intact = c[c.index("local function poolIntact"):c.index("local function poolCount")]
        for s in (
            'if type(hitPool.breakDust) ~= "table" then',
            "for _, slot in ipairs(hitPool.breakDust) do",
        ):
            self.assertIn(s, intact)
        old = c[c.index("local old = hitPool"):c.index("local made = { folder = folder")]
        self.assertIn("for _, slot in ipairs(old.breakDust or {}) do", old)
        clear = c[c.index("local function clearLook"):c.index("local function onImpact")] if "local function onImpact" in c[c.index("local function clearLook"):] else c[c.index("local function clearLook"):]
        self.assertIn("for _, slot in ipairs(p.breakDust or {}) do", clear)
        self.assertLess(pool.index('puff.Name = "HG_BreakDust"'), pool.index("table.insert(made.breakDust, { part = puff, token = 0, tween = nil })"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
