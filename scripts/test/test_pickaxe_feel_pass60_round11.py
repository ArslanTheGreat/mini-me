"""Pickaxe feel pass 60 round 11: the breaking blow throws a bigger dust puff (Mytheria) (TEST ONLY)."""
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


class PickaxeFeelPass60Round11Test(unittest.TestCase):
    def test_round_11_break_dust(self) -> None:
        j = code(JUICE)
        for s in ("breakDust = true,", "breakDustSeconds = 0.42,", "breakDustSize = 0.30,", "breakDustDrift = 0.22,"):
            self.assertIn(s, j)
        c = code(CLIENT)
        fn = c[c.index("local function breakDust"):c.index("local function breakShade")]
        for s in (
            "local seconds = math.clamp(finiteNumber(CONFIG.breakDustSeconds, 0.42), 0.2, 0.9)",
            "local size = math.clamp(finiteNumber(CONFIG.breakDustSize, 0.30), 0.12, 0.6)",
            "local drift = math.clamp(finiteNumber(CONFIG.breakDustDrift, 0.22), 0, 0.6)",
            "Size = Vector3.new(size * 2.2, size * 2.2, size * 2.2),",
            "CFrame = puff.CFrame + dir * (1.2 + drift) + Vector3.new(0, 0.25, 0),",
        ):
            self.assertIn(s, fn)
        impact = c[c.index("local function onImpact"):c.index("local function bindTool")]
        self.assertIn('runFx("break dust", breakDust, at, colour)', impact)
        self.assertIn("if breaking == true then", impact)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
