"""Pass 11 round 12: GirlCardsClient redraws pushed state without a second State server call."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round13 as cbase

ROOT = pathlib.Path(__file__).resolve().parents[2]
CARDS = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"

SPEC_PUSHED = r"""
local calls = 0
StateFn.InvokeServer = function() calls += 1; return CURRENT_STATE end
ChangedEv.OnClientEvent:Fire(CURRENT_STATE)
want(calls == 0, "Changed redraws the pushed state without another State call, got " .. calls)
RevealEv.OnClientEvent:Fire(CURRENT_STATE, "mica")
want(calls == 0, "Reveal redraws the pushed state without another State call, got " .. calls)
want(revealChip.Visible == true, "reveal chip shows from the pushed reveal state")
print("PASS10 R12 PUSH OK")
"""

SPEC_PARTY = r"""
local calls = 0
StateFn.InvokeServer = function() calls += 1; return CURRENT_STATE end
local SWAPPED = { girls = CURRENT_STATE.girls, party = { "pippa", "mica" } }
PartyFn.InvokeServer = function() return SWAPPED end
applyParty({ "pippa", "mica" })
want(calls == 0, "applyParty redraws the fresh reply without a second State call, got " .. calls)
local edge = gui:FindFirstChild("Party edge")
want(edge ~= nil, "party edge exists")
local slot = edge:FindFirstChild("Slot mica")
want(slot ~= nil, "the fresh party reply is drawn on the edge")
print("PASS10 R12 PARTY OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11Round12(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = CARDS.read_text(encoding="utf-8")
        self.changed = self.raw[self.raw.index("ChangedEv.OnClientEvent:Connect"):self.raw.index("RevealEv.OnClientEvent:Connect")]
        self.reveal = self.raw[self.raw.index("RevealEv.OnClientEvent:Connect"):self.raw.index("player.CharacterAdded:Connect")]
        self.party = self.raw[self.raw.index("applyParty = function(list)"):self.raw.index("-- Pass 90: the CARDS button is gone")]

    def test_redraw_helper_exists_and_pushes_use_it(self) -> None:
        redraw = self.raw[self.raw.index("local function redraw()"):self.raw.index("function refreshAllNow()")]
        self.assertIn("refreshCompanion()", redraw)
        self.assertIn("drawEdge()", redraw)
        self.assertIn("drawPageNow()", redraw)
        self.assertNotIn("StateFn:InvokeServer", redraw)
        refresh = self.raw[self.raw.index("function refreshAllNow()"):self.raw.index("-- Pass 5 round 3")]
        self.assertIn("state = StateFn:InvokeServer() or state", refresh)
        self.assertIn("redraw()", refresh)
        self.assertNotIn("refreshAllNow()", self.changed)
        self.assertIn("redraw()", self.changed)
        self.assertNotIn("refreshAllNow()", self.reveal)
        self.assertIn("redraw()", self.reveal)
        self.assertNotIn("refreshAllNow()", self.party)
        self.assertIn("redraw()", self.party)
        self.assertIn("refreshAllNow()", self.raw[self.raw.index("player.CharacterAdded:Connect"):])

    def run_headless(self, spec: str, marker: str) -> None:
        binary = cbase.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = cbase.SETUP.replace("__CARDS_SOURCE__", self.raw) + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "cards1012.spec.luau"
            path.write_text(cbase.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_changed_and_reveal_push_without_extra_state_call(self) -> None:
        self.run_headless(SPEC_PUSHED, "PASS10 R12 PUSH OK")

    def test_apply_party_redraws_fresh_reply_without_extra_state_call(self) -> None:
        self.run_headless(SPEC_PARTY, "PASS10 R12 PARTY OK")


if __name__ == "__main__":
    unittest.main()
