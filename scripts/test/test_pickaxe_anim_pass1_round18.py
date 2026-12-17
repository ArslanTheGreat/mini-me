"""Pickaxe feel pass 1 round 18: stale tool parent guard and safe effect calls (TEST ONLY)."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class Round18ToolGuard(unittest.TestCase):
    def test_stale_tool_is_ignored_and_new_effects_are_pcalled(self) -> None:
        c = code(CLIENT)
        self.assertIn("local function runFx(name: string, fn, ...)", c)
        helper = c[c.index("local function runFx(name: string, fn, ...)"):c.index("local function onImpact")]
        self.assertIn("local ok, err = pcall(fn, ...)", helper)
        self.assertIn('if not ok then', helper)
        self.assertIn('print(string.format("[Juice] %s failed: %s", name, tostring(err)))', helper)

        on = c[c.index("local function onImpact"):c.index("local function bindTool")]
        self.assertIn("if not state.tool then", on)
        self.assertIn("if state.tool.Parent ~= character then", on)
        self.assertIn("state.tool = nil", on)
        self.assertLess(on.index("if state.tool.Parent ~= character then"), on.index("state.tool = nil"))
        self.assertIn('runFx("slash", slash, at, colour)', on)
        self.assertIn('runFx("sparks", sparks, at, colour)', on)
        self.assertIn('runFx("impact frame", impactFrameFlash)', on)
        self.assertLess(on.index("if duplicate then"), on.index('runFx("slash"'))
        self.assertLess(on.index("flash(at, colour)"), on.index('runFx("slash"'))
        self.assertLess(on.index('runFx("slash"'), on.index('runFx("sparks"'))
        self.assertLess(on.index('runFx("sparks"'), on.index('runFx("impact frame"'))


if __name__ == "__main__":
    unittest.main()
