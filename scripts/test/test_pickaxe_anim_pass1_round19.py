"""Pickaxe feel pass 1 round 19: shared linger timer helper for effect timings (TEST ONLY)."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeJuice.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text(path).splitlines())


class Round19LingerHelper(unittest.TestCase):
    def test_linger_rejects_bad_values_and_client_uses_it(self) -> None:
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.linger(name: string, fallback: number): number", j)
        fn = j[j.index("function PickaxeJuice.linger"):j.index("function PickaxeJuice.profile")]
        self.assertIn("local value = tonumber(PickaxeJuice.CONFIG[name])", fn)
        self.assertIn("if not value or value ~= value or value <= 0 or math.abs(value) == math.huge then", fn)
        self.assertIn("return fallback", fn)
        self.assertIn("return value", fn)

        def linger(value, fallback):
            if value is None:
                return fallback
            try:
                v = float(value)
            except (TypeError, ValueError):
                return fallback
            if v != v or v <= 0 or abs(v) == float("inf"):
                return fallback
            return v

        for bad in (None, 0, -0.1, float("nan"), float("inf")):
            self.assertEqual(0.06, linger(bad, 0.06))
        self.assertEqual(0.06, linger(0.06, 0.09))
        self.assertEqual(1.0, linger("1.0", 0.5))

        c = code(CLIENT)
        fn = c[c.index("local function impactFrameFlash"):c.index("local function shake")]
        self.assertIn('local seconds = Juice.linger("impactFrameSeconds", 0.06)', fn)
        self.assertIn("TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out)", fn)
        self.assertIn("task.delay(seconds, function()", fn)
        self.assertNotIn("TweenInfo.new(CONFIG.impactFrameSeconds", fn)


if __name__ == "__main__":
    unittest.main()
