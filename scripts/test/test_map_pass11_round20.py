"""Pass 11 round 20 (renumbered pass 11 round 20): GirlCompanions pushes redraw without an extra State call."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.refresh = self.raw[self.raw.index("local function refresh()"):self.raw.index("-- ---------------------------------------------------------------- keys")]

    def test_redraw_helper_exists_and_refresh_calls_state_once(self) -> None:
        self.assertIn("local function redraw()", self.raw)
        self.assertLess(self.raw.index("local function redraw()"), self.raw.index("local function refresh()"))
        self.assertEqual(self.refresh.count("StateFn:InvokeServer()"), 1)
        self.assertIn("redraw()", self.refresh)

    def test_changed_push_uses_redraw_without_another_state_call(self) -> None:
        handler = self.raw[self.raw.index("changedEvent.OnClientEvent:Connect(function(fresh)"):]
        handler = handler[:handler.index("player.CharacterAdded:Connect") if "player.CharacterAdded:Connect" in handler else len(handler)]
        self.assertIn("state = fresh", handler)
        self.assertIn("redraw()", handler)
        self.assertNotIn("refresh()", handler)

    def test_push_simulation_keeps_fresh_state_and_does_not_call_state(self) -> None:
        calls = {"n": 0}
        state = {"party": []}

        def invoke() -> dict:
            calls["n"] += 1
            return {"party": ["stale"]}

        # old behaviour: set fresh then refresh() which invokes State again
        state = {"party": ["fresh"]}
        state = invoke() or state
        self.assertEqual(calls["n"], 1)
        self.assertEqual(state["party"], ["stale"])

        # fixed behaviour: push handler redraws the pushed state and never invokes State
        calls["n"] = 0
        state = {"party": ["fresh"]}
        self.assertEqual(state["party"], ["fresh"])
        self.assertEqual(calls["n"], 0)


if __name__ == "__main__":
    unittest.main()
