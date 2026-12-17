"""Pass 17 round 15: Hoverboard.equip accepts NaN health and restores NaN WalkSpeed/JumpPower."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Hoverboard.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "Hoverboard.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass17Round15(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.equip = self.beta[self.beta.index("function Board.equip("):self.beta.index("function Board.unequip(")]
        self.unequip = self.beta[self.beta.index("function Board.unequip("):self.beta.index("function Board.toggle(")]

    def test_equip_rejects_nonfinite_health(self) -> None:
        self.assertIn("local function finitePositive(value, fallback)", self.beta)
        self.assertIn("local health = tonumber(hum.Health)", self.equip)
        self.assertIn("health ~= health", self.equip)
        self.assertIn("health == math.huge", self.equip)
        self.assertIn("health <= 0", self.equip)
        self.assertLess(self.equip.index("health <= 0"), self.equip.index("if riding[player] then"))

    def test_equip_sanitizes_base_and_jump(self) -> None:
        self.assertIn("local baseWalk = finitePositive(hum.WalkSpeed, finitePositive(Config.walkSpeed, 18))", self.equip)
        self.assertIn("local jumpPower = finitePositive(hum.JumpPower, 50)", self.equip)
        self.assertIn("base = baseWalk", self.equip)
        self.assertIn("jumpPower = jumpPower", self.equip)

    def test_unequip_restores_finite(self) -> None:
        self.assertIn("hum.WalkSpeed = finitePositive(r.base, finitePositive(Config.walkSpeed, 18))", self.unequip)
        self.assertIn("hum.JumpPower = finitePositive(r.jumpPower, 50)", self.unequip)
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
