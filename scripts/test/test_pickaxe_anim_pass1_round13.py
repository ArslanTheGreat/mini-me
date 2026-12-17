"""Pickaxe feel pass 1 round 13: finite impact point and cleanup of the new pools on death/respawn (TEST ONLY)."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class Round13Cleanup(unittest.TestCase):
    def test_clear_look_clears_new_effects_and_bad_points_are_refused(self) -> None:
        c = code(CLIENT)
        on = c[c.index("local function onImpact"):c.index("local function bindTool")]
        self.assertIn('if typeof(at) ~= "Vector3" then', on)
        self.assertIn("if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then", on)
        self.assertLess(on.index("typeof(at) ~= \"Vector3\""), on.index("local character = state.character"))

        look = c[c.index("local function clearLook()"):c.index("local function pickNow()")]
        self.assertIn("for _, slot in ipairs(p.slash or {}) do", look)
        self.assertIn("for _, tween in ipairs(slot.tweens) do", look)
        self.assertIn("tween:Cancel()", look)
        self.assertIn("arc.Transparency = 1", look)
        self.assertIn("arc.CFrame = PARK", look)
        self.assertIn("for _, slot in ipairs(p.sparks or {}) do", look)
        self.assertIn("slot.tween:Cancel()", look)
        self.assertIn("slot.part.Transparency = 1", look)
        self.assertIn("state.impactToken += 1", look)
        self.assertIn("impactFrame.Visible = false", look)
        self.assertIn("impactFrame.BackgroundTransparency = 1", look)
        self.assertIn("impactTint.Enabled = false", look)


if __name__ == "__main__":
    unittest.main()
