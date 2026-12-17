"""Pass 6 round 10: GirlCardsClient filter grid follows the live camera."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass5_round3 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
CARDS = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"

SPEC_NIL = r"""
want(filterBar.Size.YO == 94, "seven filters wrap to 94 px at 320 px with no camera, got " .. tostring(filterBar.Size.YO))
print("PASS6 R10 NIL OK")
"""

SPEC_SWAP = r"""
want(filterBar.Size.YO == 94, "starts wrapped at 320 px")
local cam1 = newInstance("Part", "Camera")
cam1.ViewportSize = { X = 1280, Y = 720 }
workspace.CurrentCamera = cam1
workspace:GetPropertyChangedSignal("CurrentCamera"):Fire()
want(filterBar.Size.YO == 44, "1280 camera makes one filter row, got " .. tostring(filterBar.Size.YO))
local wideCell = filterLayout.CellSize.XO
want(wideCell > 100, "wide filter cell, got " .. tostring(wideCell))
local cam2 = newInstance("Part", "Camera")
cam2.ViewportSize = { X = 320, Y = 568 }
workspace.CurrentCamera = cam2
workspace:GetPropertyChangedSignal("CurrentCamera"):Fire()
want(filterBar.Size.YO == 94, "replacement 320 camera wraps the filters again, got " .. tostring(filterBar.Size.YO))
want(filterLayout.CellSize.XO == 69, "320 px cells are 69 px, got " .. tostring(filterLayout.CellSize.XO))
cam1.ViewportSize = { X = 1280, Y = 720 }
cam1:GetPropertyChangedSignal("ViewportSize"):Fire()
want(filterBar.Size.YO == 94, "old camera resize is ignored after the swap, got " .. tostring(filterBar.Size.YO))
print("PASS6 R10 SWAP OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass6Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.src = CARDS.read_text(encoding="utf-8")

    def test_live_camera_rebind_is_present_and_old_listener_stays(self) -> None:
        for phrase in (
            "local filterCamera = nil",
            "local filterCameraConn = nil",
            "local function bindFilterCamera()",
            "if hasFilterCamera and camera == filterCamera then",
            "filterCameraConn:Disconnect()",
            'camera:GetPropertyChangedSignal("ViewportSize"):Connect(layoutFilters)',
            'workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindFilterCamera)',
            "bindFilterCamera()",
        ):
            self.assertIn(phrase, self.src, phrase)
        self.assertIn("layoutFilters()\n\ntask.spawn", self.src, "the old pass 3 layout anchor stays intact")

    def run_cards(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        shim = base.CARD_SHIM
        shim = shim.replace(
            'local Roster = { families = {}, tiers = { "common" } }',
            'local Roster = { families = { "a", "b", "c", "d", "e", "f" }, tiers = { "common" } }',
        )
        shim = shim.replace(
            'local workspace = { CurrentCamera = nil, FindFirstChild = function() return nil end }',
            'local workspace = newInstance("Workspace", "Workspace")\nworkspace.CurrentCamera = nil',
        )
        assert "newInstance(\"Workspace\"" in shim
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "cards6.spec.luau"
            path.write_text(shim + "\n" + self.src + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_no_camera_keeps_filters_wrapped_at_320(self) -> None:
        self.run_cards(SPEC_NIL, "PASS6 R10 NIL OK")

    def test_camera_swap_reflows_filters_and_ignores_the_old_camera(self) -> None:
        self.run_cards(SPEC_SWAP, "PASS6 R10 SWAP OK")


if __name__ == "__main__":
    unittest.main()
